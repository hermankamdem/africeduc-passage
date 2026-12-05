import pytest
from django.contrib.auth import get_user_model
from django.urls import reverse


@pytest.mark.django_db
def test_le_superutilisateur_peut_ouvrir_la_gestion_des_utilisateurs(client):
    get_user_model().objects.create_superuser("root", password="Motdepasse-Solide-42")
    client.login(username="root", password="Motdepasse-Solide-42")
    assert client.get(reverse("admin:accounts_user_changelist")).status_code == 200
    assert client.get(reverse("admin:accounts_user_add")).status_code == 200