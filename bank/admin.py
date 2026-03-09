from django.contrib import admin
from .models import Donor, BloodStock, BloodRequest

admin.site.register(Donor)
admin.site.register(BloodStock)
# BloodRequest admin with approve action
@admin.action(description="Approve selected requests")
def approve_request(modeladmin, request, queryset):
    for req in queryset:
        if req.status != "Approved":
            # Reduce stock
            try:
                stock = BloodStock.objects.get(blood_group=req.blood_group)
                if stock.units >= req.units:
                    stock.units -= req.units
                    stock.save()
                    req.status = "Approved"
                    req.save()
                else:
                    req.status = "Rejected (Not enough stock)"
                    req.save()
            except BloodStock.DoesNotExist:
                req.status = "Rejected (Stock not found)"
                req.save()

class BloodRequestAdmin(admin.ModelAdmin):
    list_display = ('patient_name', 'blood_group', 'units', 'status')
    actions = [approve_request]

admin.site.register(BloodRequest, BloodRequestAdmin)
