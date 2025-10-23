from django.contrib import admin
from inscription.models import Inscription, Session, Summary, Speaker
from django.http import HttpResponse
from openpyxl import Workbook

# Register your models here.

@admin.action(description="Exporter en Excel")
def export_inscriptions_xlsx(modeladmin, request, queryset):
    wb = Workbook()
    ws = wb.active
    ws.title = "Inscriptions"

    # En-têtes
    headers = ["Nom", "Prénom", "Genre", "Mail", "Métier", "Etablissement", "Niveau d'enseignement", "Discipline enseignée", "Présence", "Repas", "Rôle", "Accessibilité", "Allergy"]
    ws.append(headers)

    # Données
    for obj in queryset:
        # Conversion des JSONField en chaînes lisibles
        attendance_str = ", ".join(obj.attendance) if obj.attendance else ""
        lunches_str = ", ".join(obj.lunches) if obj.lunches else ""
        
        ws.append([
            obj.name,
            obj.surname,
            obj.gender,
            obj.mail,
            obj.job,
            obj.institution,
            obj.teaching_level,
            obj.teaching_subject,
            attendance_str,
            lunches_str,
            obj.role,
            obj.accessibility,
            obj.allergy,
        ])

    # Réponse HTTP avec fichier XLSX
    response = HttpResponse(
        content_type='application/vnd.openxmlformats-officedocument.spreadsheetml.sheet',
    )
    response['Content-Disposition'] = 'attachment; filename="inscriptions.xlsx"'
    wb.save(response)
    return response

@admin.register(Inscription)
class InscriptionAdmin(admin.ModelAdmin):
    list_display = ("name", "surname", "mail", "gender", "job")
    list_filter = ("gender", "job", "teaching_level")
    search_fields = ("name", "surname", "mail", "institution")
    actions = [export_inscriptions_xlsx]

admin.site.register(Session)
admin.site.register(Speaker)
admin.site.register(Summary)

