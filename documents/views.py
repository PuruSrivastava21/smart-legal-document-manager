from django.shortcuts import render, get_object_or_404, redirect
from django.http import HttpResponse
from django.db import transaction
from .models import Document, DocumentVersion
from .utils import compare_versions, is_significant_change, notify_async


# Create a new document
def create_document(request):

    if request.method == "POST":

        title = request.POST.get("title")
        content = request.POST.get("content")

        with transaction.atomic():

            doc = Document.objects.create(title=title)

            DocumentVersion.objects.create(
                document=doc,
                content=content,
                created_by=None,
                version_number=1
            )

        return redirect("document_detail", doc.id)

    return render(request, "documents/create_document.html")


# Update document text (creates new version)
def update_document(request, doc_id):

    doc = get_object_or_404(Document, id=doc_id)

    if request.method == "POST":

        content = request.POST.get("content")

        last_version = doc.versions.last()

        if last_version and last_version.content == content:
            return HttpResponse("No changes detected")

        new_version = last_version.version_number + 1

        with transaction.atomic():

            DocumentVersion.objects.create(
                document=doc,
                content=content,
                created_by=None,
                version_number=new_version
            )

        # SMART NOTIFICATION SYSTEM
        if last_version and is_significant_change(last_version.content, content):
            notify_async(f"Document '{doc.title}' was significantly updated")

        return redirect("document_detail", doc.id)

    return render(request, "documents/update_document.html", {"document": doc})


# View document and version history
def document_detail(request, doc_id):

    doc = get_object_or_404(Document, id=doc_id)

    versions = doc.versions.all().order_by("-version_number")

    return render(request, "documents/document_detail.html", {
        "document": doc,
        "versions": versions
    })


# Compare two document versions
def compare_view(request, v1_id, v2_id):

    v1 = get_object_or_404(DocumentVersion, id=v1_id)
    v2 = get_object_or_404(DocumentVersion, id=v2_id)

    diff = compare_versions(v1.content, v2.content)

    return render(request, "documents/compare_versions.html", {
        "diff": diff,
        "v1": v1,
        "v2": v2
    })


def delete_version(request, version_id):

    version = get_object_or_404(DocumentVersion, id=version_id)

    doc_id = version.document.id

    version.delete()

    return redirect("document_detail", doc_id)



def delete_document(request, doc_id):

    doc = get_object_or_404(Document, id=doc_id)

    doc.delete()

    return redirect("/create/")


def document_list(request):

    documents = Document.objects.all().order_by("-created_at")

    return render(request, "documents/document_list.html", {
        "documents": documents
    })