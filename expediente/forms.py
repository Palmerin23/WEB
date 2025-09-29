from django import forms

class DocumentoForm(forms.Form):
    nombre = forms.CharField(max_length=100)
    descripcion = forms.CharField(widget=forms.Textarea)
    imagen = forms.ImageField(required=True)      # valida que sea imagen (Pillow requerido)
    archivo_pdf = forms.FileField(required=True)

    def clean_imagen(self):
        imagen = self.cleaned_data.get('imagen')
        if imagen:
            # Tipo MIME típico de imágenes: image/*
            if not imagen.content_type.startswith('image/'):
                raise forms.ValidationError('El archivo no parece una imagen válida.')
            if imagen.size > 5 * 1024 * 1024:  # 5 MB límite (opcional)
                raise forms.ValidationError('La imagen no debe superar 5 MB.')
        return imagen

    def clean_archivo_pdf(self):
        archivo = self.cleaned_data.get('archivo_pdf')
        if archivo:
            # validación por extensión + tipo MIME (fallback)
            if not archivo.name.lower().endswith('.pdf'):
                raise forms.ValidationError('Solo se permiten archivos PDF (extensión .pdf).')
            if archivo.content_type != 'application/pdf':
                raise forms.ValidationError('El archivo no tiene el tipo MIME esperado de PDF.')
            if archivo.size > 10 * 1024 * 1024:  # 10 MB
                raise forms.ValidationError('El PDF no debe superar 10 MB.')
        return archivo
