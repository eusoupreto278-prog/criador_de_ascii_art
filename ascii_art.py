def gerar(caminho_imagem, caminho_ascii_art):
    from pywhatkit import image_to_ascii_art

    image_to_ascii_art(caminho_imagem, caminho_ascii_art)

gerar(r'C:\Users\Naama\Downloads\images.png', r'C:\Users\Naama\Downloads\teste.txt')