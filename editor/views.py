import base64, io, uuid, math, numpy as np
from PIL import Image, ImageEnhance, ImageOps
from django.conf import settings
from django.shortcuts import render
from .forms import ImageEditForm

def index(request):
    url = None
    if request.method == "POST":
        form = ImageEditForm(request.POST, request.FILES)
        if form.is_valid():
            # origem
            if form.cleaned_data['image']:
                img = Image.open(form.cleaned_data['image'])
            else:
                header, data = form.cleaned_data['snapshot'].split(',', 1)
                img = Image.open(io.BytesIO(base64.b64decode(data)))
            img = img.convert('RGB')

            # geométrico
            r = form.cleaned_data['rotation']
            s = form.cleaned_data['scale']
            sh= form.cleaned_data['shear']
            rad = math.radians
            a =  s * math.cos(rad(r))
            b =  s * math.sin(rad(r + sh))
            d = -s * math.sin(rad(r))
            e =  s * math.cos(rad(r + sh))
            img = img.transform(img.size, Image.AFFINE, (a, b, 0, d, e, 0))

            # brilho/contraste
            img = ImageEnhance.Brightness(img).enhance(form.cleaned_data['brightness'])
            img = ImageEnhance.Contrast(img).enhance(form.cleaned_data['contrast'])

            # intensidade
            mode = form.cleaned_data['intensity']
            if mode == 'gamma':
                img = ImageOps.gamma(img, 0.4)
            elif mode == 'log':
                arr = np.log1p(np.asarray(img)/255)/np.log(2)
                img = Image.fromarray((arr*255).astype(np.uint8))

            if form.cleaned_data['negative']:
                img = ImageOps.invert(img)

            # salvar
            fname = f"{uuid.uuid4().hex}.png"
            path  = settings.MEDIA_ROOT / fname
            img.save(path)
            url = settings.MEDIA_URL + fname
    else:
        form = ImageEditForm()

    return render(request, 'editor/index.html', {'form': form, 'processed_url': url})