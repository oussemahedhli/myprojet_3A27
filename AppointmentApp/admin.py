from datetime import datetime, timedelta

from django.contrib import admin
from django.utils import timezone

from .models import Appointment


class AppointmentDateFilter(admin.SimpleListFilter):
    title = 'date du rendez-vous'
    parameter_name = 'appointment_date'

    def lookups(self, request, model_admin):
        return (
            ('today', "Aujourd'hui"),
            ('week', 'Cette semaine'),
            ('upcoming', 'À venir'),
        )

    def queryset(self, request, queryset):
        today = timezone.localdate()

        if self.value() == 'today':
            start = timezone.make_aware(datetime.combine(today, datetime.min.time()))
            end = start + timedelta(days=1)
            return queryset.filter(appointment_date__gte=start, appointment_date__lt=end)

        if self.value() == 'week':
            week_start = today - timedelta(days=today.weekday())
            start = timezone.make_aware(datetime.combine(week_start, datetime.min.time()))
            end = start + timedelta(days=7)
            return queryset.filter(appointment_date__gte=start, appointment_date__lt=end)

        if self.value() == 'upcoming':
            return queryset.filter(appointment_date__gt=timezone.now())

        return queryset


class AppointmentInline(admin.StackedInline):
    model = Appointment
    fk_name = 'patient'
    extra = 0
    readonly_fields = ('created_at', 'updated_at')


@admin.register(Appointment)
class AppointmentAdmin(admin.ModelAdmin):
    list_display = (
        'appointment_date',
        'doctor',
        'patient',
        'duration_minutes',
        'status',
    )
    list_filter = ('status', 'doctor', AppointmentDateFilter)
    search_fields = (
        'patient__last_name',
        'patient__national_id',
        'doctor__last_name',
        'doctor__license_number',
    )
    ordering = ('-appointment_date',)
    readonly_fields = ('created_at', 'updated_at')
    fieldsets = (
        ('Participants', {'fields': ('doctor', 'patient')}),
        ('Planification', {'fields': ('appointment_date', 'duration_minutes', 'status')}),
        ('Dossier', {'fields': ('reason', 'prescription')}),
        ('Suivi', {'fields': ('created_at', 'updated_at')}),
    )
    actions = ('confirm_selected', 'cancel_selected')

    @admin.action(description='Confirmer les rendez-vous sélectionnés')
    def confirm_selected(self, request, queryset):
        queryset.update(status=Appointment.Status.CONFIRMED)

    @admin.action(description='Annuler les rendez-vous sélectionnés')
    def cancel_selected(self, request, queryset):
        queryset.update(status=Appointment.Status.CANCELLED)
