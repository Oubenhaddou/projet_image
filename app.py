from flask import Flask, render_template, request, send_file
from PIL import Image, ImageFilter, ImageEnhance, ImageOps
import os
from io import BytesIO

app = Flask(__name__)

UPLOAD_FOLDER = 'uploads'
if not os.path.exists(UPLOAD_FOLDER):
    os.makedirs(UPLOAD_FOLDER)

app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER

def apply_grayscale(image):
    return ImageOps.grayscale(image).convert('RGB')

def apply_sepia(image):
    grayscale = ImageOps.grayscale(image)
    sepia = Image.new('RGB', image.size)
    pixels = sepia.load()
    gray_pixels = grayscale.load()
    
    for y in range(image.size[1]):
        for x in range(image.size[0]):
            gray = gray_pixels[x, y]
            r = min(255, int(gray * 1.2))
            g = int(gray * 0.9)
            b = int(gray * 0.7)
            pixels[x, y] = (r, g, b)
    return sepia

def apply_neon(image):
    enhancer = ImageEnhance.Color(image)
    neon = enhancer.enhance(2.5)
    enhancer = ImageEnhance.Contrast(neon)
    neon = enhancer.enhance(2.0)
    return neon

def apply_invert(image):
    return ImageOps.invert(image.convert('RGB'))

def apply_blur(image):
    return image.filter(ImageFilter.GaussianBlur(radius=10))

def apply_pixelate(image):
    small = image.resize((image.size[0] // 20, image.size[1] // 20), Image.NEAREST)
    return small.resize(image.size, Image.NEAREST)

def apply_mirror(image):
    return ImageOps.mirror(image)

def apply_edges(image):
    return image.filter(ImageFilter.FIND_EDGES)

def apply_glitch(image):
    r, g, b = image.split()
    r = ImageOps.offset(r, 10, 0)
    b = ImageOps.offset(b, -10, 0)
    return Image.merge('RGB', (r, g, b))

def apply_watercolor(image):
    smooth = image.filter(ImageFilter.SMOOTH_MORE)
    smooth = smooth.filter(ImageFilter.SMOOTH_MORE)
    enhancer = ImageEnhance.Color(smooth)
    watercolor = enhancer.enhance(1.5)
    return watercolor

def apply_rotation(image):
    return image.rotate(90, expand=True)

def apply_contour(image):
    return image.filter(ImageFilter.CONTOUR)

def apply_sharpen(image):
    return image.filter(ImageFilter.SHARPEN)

def apply_emboss(image):
    return image.filter(ImageFilter.EMBOSS)

# Routes Flask

@app.route('/')
def home():
    return render_template('image_editor.html')
@app.route('/upload', methods=['POST'])
def upload_image():
    if 'image' not in request.files:
        return "Aucune image téléchargée", 400
    file = request.files['image']
    if file.filename == '':
        return "Aucun fichier sélectionné", 400
    effect = request.form.get('effect', 'grayscale')
    image = Image.open(file)
    if effect == 'grayscale':
        processed = apply_grayscale(image)
    elif effect == 'sepia':
        processed = apply_sepia(image)
    elif effect == 'neon':
        processed = apply_neon(image)
    elif effect == 'invert':
        processed = apply_invert(image)
    elif effect == 'blur':
        processed = apply_blur(image)
    elif effect == 'pixelate':
        processed = apply_pixelate(image)
    elif effect == 'mirror':
        processed = apply_mirror(image)
    elif effect == 'edges':
        processed = apply_edges(image)
    elif effect == 'glitch':
        processed = apply_glitch(image)
    elif effect == 'watercolor':
        processed = apply_watercolor(image)
    elif effect == 'rotation':
        processed = apply_rotation(image)
    elif effect == 'contour':
        processed = apply_contour(image)
    elif effect == 'sharpen':
        processed = apply_sharpen(image)
    elif effect == 'emboss':
        processed = apply_emboss(image)
    else:
        processed = image
    
    img_io = BytesIO()
    processed.save(img_io, 'PNG')
    img_io.seek(0)
    
    return send_file(img_io, mimetype='image/png')

if __name__ == '__main__':
    app.run(debug=True)