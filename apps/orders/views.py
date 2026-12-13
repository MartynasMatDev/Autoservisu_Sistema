from django.shortcuts import get_object_or_404, render

from apps.accounts.models import Meistras
from apps.main.prototype import prototype_submit
from apps.main.roles import Role, get_role, role_required
from apps.orders.forms import MeistroUzsakymasForm, UzsakymasForm, UzsakymoDalisForm
from apps.orders.models import Uzsakymas, UzsakymoDalis
from apps.vehicles.models import Vizitas
from apps.inventory.models import Dalis
from django.contrib import messages
from django.shortcuts import get_object_or_404, redirect, render
from django.db.models import F
from django.views.decorators.http import require_POST
from django.db import transaction
from django.http import JsonResponse

from decimal import Decimal

STAFF = (Role.VADYBININKAS, Role.MEISTRAS)


def _orders_for(user):
    qs = Uzsakymas.objects.select_related(
        "vizitas__automobilis__savininkas", "meistras", "vadybininkas"
    ).prefetch_related("paslaugos")
    if get_role(user) == Role.MEISTRAS:
        qs = qs.filter(meistras=user.meistras)
    return qs


def _initial_from_visit(request):
    """Prefill a new order when created from a visit (?vizitas=<pk>)."""
    vizitas = Vizitas.objects.filter(pk=request.GET.get("vizitas") or None).first()
    if not vizitas:
        return {}
    return {"vizitas": vizitas, "automobilis": vizitas.automobilis}


@role_required(*STAFF)
def order_list(request):
    return render(
        request, "orders/order_list.html", {"orders": _orders_for(request.user)}
    )


def recalculate_total(order):
    """One place for the price calculation, so every view uses the same logic."""
    services_total = sum(
        (service.kaina for service in order.paslaugos.all()),
        Decimal("0.00"),
    )
    parts_total = sum(
        (
            entry.dalis.kaina * entry.kiekis
            for entry in order.dalys_irasai.select_related("dalis")
        ),
        Decimal("0.00"),
    )
    order.bendra_kaina = services_total + parts_total
    order.save(update_fields=["bendra_kaina"])


@role_required(*STAFF)
def part_search(request):
    q = request.GET.get("q", "").strip()
    results = []
    if len(q) >= 2:
        for d in Dalis.objects.filter(pavadinimas__icontains=q)[:10]:
            results.append({"id": d.pk, "name": str(d), "likutis": d.likutis, "kaina": str(d.kaina)})
    return JsonResponse({"results": results})

def add_part_to_order(order, dalis, kiekis):
    """Takes stock and adds the part to the order. Returns False if there isn't enough stock."""
    taken = Dalis.objects.filter(pk=dalis.pk, likutis__gte=kiekis).update(
        likutis=F("likutis") - kiekis
    )
    if not taken:
        return False
    updated = UzsakymoDalis.objects.filter(uzsakymas=order, dalis=dalis).update(
        kiekis=F("kiekis") + kiekis
    )
    if not updated:
        UzsakymoDalis.objects.create(uzsakymas=order, dalis=dalis, kiekis=kiekis)
    return True

@role_required(Role.VADYBININKAS)
@require_POST
def order_add_part(request, pk):
    order = get_object_or_404(Uzsakymas, pk=pk)
    form = UzsakymoDalisForm(request.POST)

    if form.is_valid():
        dalis = form.cleaned_data["dalis"]
        kiekis = form.cleaned_data["kiekis"]

        with transaction.atomic():
            if not add_part_to_order(order, dalis, kiekis):
                messages.error(request, f"Nepakanka dalių sandėlyje: {dalis}.")
                return redirect("orders:order_detail", pk=order.pk)
            recalculate_total(order)

        messages.success(request, "Dalis pridėta prie užsakymo.")
    else:
        messages.error(request, "Dalies pridėti nepavyko - patikrinkite pasirinkimą ir kiekį.")

    return redirect("orders:order_detail", pk=order.pk)

def _read_parts(request):
    """Reads the part list sent by the page. Returns (list of (dalis, kiekis), has_error)."""
    parts = []
    for pid, qty in zip(request.POST.getlist("part_id"), request.POST.getlist("part_qty")):
        check = UzsakymoDalisForm({"dalis": pid, "kiekis": qty})
        if not check.is_valid():
            return [], True
        parts.append((check.cleaned_data["dalis"], check.cleaned_data["kiekis"]))
    return parts, False


@role_required(Role.VADYBININKAS)
def order_create(request):
    if request.method == "POST":
        form = UzsakymasForm(request.POST)
        parts, parts_error = _read_parts(request)
        if form.is_valid() and not parts_error:
            try:
                with transaction.atomic():
                    order = form.save(commit=False)
                    order.vadybininkas = request.user.vadybininkas
                    order.save()
                    form.save_m2m()
                    for dalis, kiekis in parts:
                        if not add_part_to_order(order, dalis, kiekis):
                            raise ValueError(f"Nepakanka dalių sandėlyje: {dalis}.")
                    recalculate_total(order)
            except ValueError as e:
                messages.error(request, str(e))
            else:
                messages.success(request, "Užsakymas sėkmingai sukurtas.")
                return redirect("orders:order_list")
        else:
            messages.error(request, "Užsakymas neišsaugotas - ištaisykite klaidas.")
    else:
        form = UzsakymasForm(initial=_initial_from_visit(request))
    return render(request, "orders/order_form.html", {"form": form})


@role_required(*STAFF)
def order_detail(request, pk):
    order = get_object_or_404(_orders_for(request.user), pk=pk)
    return render(request, "orders/order_detail.html", {"order": order, "part_form": UzsakymoDalisForm()})


@role_required(*STAFF)
def order_edit(request, pk):
    order = get_object_or_404(_orders_for(request.user), pk=pk)
    form_class = (
        UzsakymasForm
        if get_role(request.user) == Role.VADYBININKAS
        else MeistroUzsakymasForm
    )
    if request.method == "POST":
        form = form_class(request.POST, instance=order)
        parts, parts_error = _read_parts(request)
        if form.is_valid() and not parts_error:
            try:
                with transaction.atomic():
                    order = form.save()
                    for dalis, kiekis in parts:
                        if not add_part_to_order(order, dalis, kiekis):
                            raise ValueError(f"Nepakanka dalių sandėlyje: {dalis}.")
                    recalculate_total(order)
            except ValueError as e:
                messages.error(request, str(e))
            else:
                messages.success(request, "Užsakymas sėkmingai atnaujintas.")
                return redirect("orders:order_detail", pk=order.pk)
        else:
            messages.error(request, "Užsakymas neišsaugotas - ištaisykite klaidas.")
    else:
        form = form_class(instance=order)
    return render(request, "orders/order_form.html", {"form": form, "order": order})


@role_required(Role.VADYBININKAS)
def assign_master(request, pk):
    order = get_object_or_404(Uzsakymas, pk=pk)
    if request.method == "POST":
        # full implementation goes here: order.meistras = Meistras(pk=POST
        # ["meistras"]), check max_uzsakymu_skaicius, update uzimtas
        return prototype_submit(request, "orders:order_detail", pk)
    masters = Meistras.objects.filter(uzimtas=False)
    return render(
        request, "orders/assign_master.html", {"order": order, "masters": masters}
    )
