# packages: django
# task: single-file Django app
import django
from django.conf import settings

settings.configure(
    DEBUG=True, SECRET_KEY="dev-only", ROOT_URLCONF=__name__, ALLOWED_HOSTS=["*"],
    DATABASES={"default": {"ENGINE": "django.db.backends.sqlite3", "NAME": ":memory:"}},
    INSTALLED_APPS=["django.contrib.contenttypes", "django.contrib.auth"],
    DEFAULT_AUTO_FIELD="django.db.models.BigAutoField",
)
django.setup()

from django.core.management import call_command
from django.db import connection, models
from django.db.models import Count
from django.http import JsonResponse
from django.test import Client
from django.urls import path


class Note(models.Model):
    title = models.CharField(max_length=100)
    done = models.BooleanField(default=False)

    class Meta:
        app_label = "auth"


def notes(request):
    return JsonResponse({"notes": list(Note.objects.order_by("id").values("title", "done"))})


urlpatterns = [path("notes/", notes, name="notes")]

call_command("migrate", verbosity=0)
with connection.schema_editor() as editor:
    editor.create_model(Note)

Note.objects.bulk_create([Note(title="write"), Note(title="test", done=True)])
print(Client().get("/notes/").json())
print(Note.objects.filter(done=True).count())
print(list(Note.objects.values("done").annotate(n=Count("id"))))
