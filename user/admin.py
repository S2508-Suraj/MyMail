from django.contrib import admin
from .models import *

class contactInfoAdmin(admin.ModelAdmin):
    list_display = ('Name','Mobile','Email','Msg')

admin.site.register(contactInfo,contactInfoAdmin)

########################################################
class ugalleryAdmin(admin.ModelAdmin):
    list_display = ('id','gdes','picture')
admin.site.register(ugallery,ugalleryAdmin)


##############################################################
class myregisterAdmin(admin.ModelAdmin):
    list_display = ('name','uname','passwd','address','pic')

admin.site.register(myregister,myregisterAdmin)


##########################################################################

class registermsgAdmin(admin.ModelAdmin):
    list_display = ('id','msgfrom','msgto','msgtitle','msgdesc','msgtime','status','isstar','isdeleted','msgfile','deletebysender','deletebyrec')

admin.site.register(message,registermsgAdmin)

# Register your models here.
