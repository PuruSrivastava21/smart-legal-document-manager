from django.urls import path
from . import views

urlpatterns = [

    path("create/", views.create_document, name="create_document"),

    path("document/<int:doc_id>/", views.document_detail, name="document_detail"),

    path("update/<int:doc_id>/", views.update_document, name="update_document"),

    path("compare/<int:v1_id>/<int:v2_id>/", views.compare_view, name="compare_versions"),

    path("delete-version/<int:version_id>/", views.delete_version, name="delete_version"),

    path("delete-document/<int:doc_id>/", views.delete_document, name="delete_document"),

    path("", views.document_list, name="document_list"),

]