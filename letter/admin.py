from django.contrib import admin
from .models import incoming, IncomingHistory  # ✅ Correct model names

class IncomingAdmin(admin.ModelAdmin):
    list_display = ('dateL', 'particular', 'address', 'action', 'remark')

class IncomingHistoryAdmin(admin.ModelAdmin):
    list_display = ('original_id', 'dateL', 'particular', 'change_type', 'changed_at')
    list_filter = ('change_type', 'changed_at')
    search_fields = ('particular', 'remark')

admin.site.register(incoming, IncomingAdmin)
admin.site.register(IncomingHistory, IncomingHistoryAdmin)


from django.contrib import admin
from .models import ArchivedOutgoing

class ArchivedOutgoingAdmin(admin.ModelAdmin):
    list_display = ('original_id', 'particularO', 'action_type', 'action_date')
    search_fields = ('sender', 'location', 'remarkO')
    list_filter = ('action_type', 'action_date')

admin.site.register(ArchivedOutgoing, ArchivedOutgoingAdmin)




