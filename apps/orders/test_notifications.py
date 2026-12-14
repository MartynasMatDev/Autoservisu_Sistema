"""Funkcija „El. laiškų siuntimas kliento informavimui“ (Viltė Gluoksnytė)."""

import datetime as dt
from decimal import Decimal
from unittest import mock

from django.core import mail
from django.test import TestCase
from django.urls import reverse

from apps.accounts.models import Klientas, Meistras, Vadybininkas
from apps.orders import notifications
from apps.orders.models import Uzsakymas
from apps.vehicles.models import Automobilis, Vizitas


class InformuotiKlientaTests(TestCase):
    @classmethod
    def setUpTestData(cls):
        cls.klientas = Klientas.objects.create_user(
            "kl",
            email="jonas@example.com",
            password="x",
            first_name="Jonas",
            adresas="Vilnius",
            sutinka_gauti_pranesimus=True,
        )
        vadybininkas = Vadybininkas.objects.create_user(
            "vad",
            password="x",
            idarbinimo_data="2021-01-01",
            atlyginimas=2000,
            darbo_telefonas="+37060000000",
        )
        automobilis = Automobilis.objects.create(
            savininkas=cls.klientas,
            vin="WVWZZZ1KZ6W000001",
            valstybinis_nr="ABC123",
            marke="VW",
            modelis="Golf",
        )
        vizitas = Vizitas.objects.create(
            automobilis=automobilis, data=dt.date(2026, 12, 1), laikas=dt.time(9)
        )
        cls.uzsakymas = Uzsakymas.objects.create(
            vizitas=vizitas,
            vadybininkas=vadybininkas,
            busena=Uzsakymas.Busena.VYKDOMAS,
            bendra_kaina=Decimal("121.00"),
            planuojama_pabaigos_data=dt.date(2026, 12, 5),
            pastaba="Pakeistas filtras",
        )

    def test_laiskas_issiunciamas_savininkui(self):
        self.assertTrue(notifications.informuoti_klienta(self.uzsakymas))
        self.assertEqual(len(mail.outbox), 1)
        laiskas = mail.outbox[0]
        self.assertEqual(laiskas.to, ["jonas@example.com"])
        self.assertEqual(laiskas.subject, f"Užsakymas #{self.uzsakymas.pk} atnaujintas")
        for tekstas in (
            "Vykdomas",
            "2026-12-05",
            "121.00 €",
            "Pakeistas filtras",
            "ABC123",
        ):
            with self.subTest(tekstas=tekstas):
                self.assertIn(tekstas, laiskas.body)

    def test_nesutinka_gauti_pranesimu(self):
        Klientas.objects.filter(pk=self.klientas.pk).update(
            sutinka_gauti_pranesimus=False
        )
        self.uzsakymas.refresh_from_db()
        self.assertFalse(notifications.informuoti_klienta(self.uzsakymas))
        self.assertEqual(mail.outbox, [])

    def test_siuntimo_klaida_nestabdo(self):
        with (
            mock.patch.object(notifications, "send_mail", side_effect=OSError("SMTP")),
            self.assertLogs(notifications.logger, "ERROR"),
        ):
            self.assertFalse(notifications.informuoti_klienta(self.uzsakymas))


class UzsakymoRedagavimasSiunciaLaiskaTests(InformuotiKlientaTests):
    """PA „Redaguoti užsakymą“: laiškas išeina automatiškai, kai būsena → „atliktas“."""

    def setUp(self):
        meistras = Meistras.objects.create_user(
            "meist",
            password="x",
            kvalifikacija="Bendras remontas",
            valandinis_ikainis=20,
            idarbinimo_data="2022-01-01",
        )
        Uzsakymas.objects.filter(pk=self.uzsakymas.pk).update(meistras=meistras)
        self.client.force_login(meistras)
        self.url = reverse("orders:order_edit", args=[self.uzsakymas.pk])

    def test_atliktas_siuncia_laiska(self):
        self.client.post(self.url, {"busena": "atliktas", "pastaba": ""})
        self.assertEqual(len(mail.outbox), 1)
        self.assertIn("Atliktas", mail.outbox[0].body)

    def test_kita_busena_laisko_nesiuncia(self):
        self.client.post(self.url, {"busena": "laukiaDaliu", "pastaba": ""})
        self.assertEqual(mail.outbox, [])

    def test_pakartotinis_atliktas_laisko_nesiuncia(self):
        Uzsakymas.objects.filter(pk=self.uzsakymas.pk).update(busena="atliktas")
        self.client.post(self.url, {"busena": "atliktas", "pastaba": "x"})
        self.assertEqual(mail.outbox, [])
