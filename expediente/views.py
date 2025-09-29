

# Create your views here.
from django.shortcuts import render
from .forms import DocumentoForm
import base64

def subir_documento(request):
    if request.method == 'POST':
        form = DocumentoForm(request.POST, request.FILES)
        if form.is_valid():
            imagen = form.cleaned_data['imagen']
            archivo_pdf = form.cleaned_data['archivo_pdf']

            # Preparar info para mostrar (no guardamos en disco)
            imagen_info = {
                'name': imagen.name,
                'size': imagen.size,
                'content_type': imagen.content_type,
            }
            pdf_info = {
                'name': archivo_pdf.name,
                'size': archivo_pdf.size,
                'content_type': archivo_pdf.content_type,
            }

            # OPCIONAL: crear vista previa en base64 de la imagen (útil para ver la imagen sin guardarla)
            imagen_preview = None
            try:
                img_bytes = imagen.read()
                img_b64 = base64.b64encode(img_bytes).decode('ascii')
                imagen_preview = f"data:{imagen.content_type};base64,{img_b64}"
            except Exception:
                imagen_preview = None

            context = {
                'nombre': form.cleaned_data['nombre'],
                'descripcion': form.cleaned_data['descripcion'],
                'imagen_info': imagen_info,
                'pdf_info': pdf_info,
                'imagen_preview': imagen_preview,
            }
            return render(request, 'expediente/exito.html', context)
    else:
        form = DocumentoForm()
    return render(request, 'expediente/subir.html', {'form': form})
