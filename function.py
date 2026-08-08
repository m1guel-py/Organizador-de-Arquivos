from pathlib import Path
import shutil

def list_files():
    directory = Path.home() / "Downloads"
    hm = Path.home()
    Imagens = hm / "Imagens"
    Doc = hm / "Documentos"
    Comp = hm / "Compressado"
    video = hm / "Videos"
    quant = 0  

    for item in directory.iterdir():
        match item.suffix:
            case ".png" | ".jpg":
                shutil.move(directory / item.name, Imagens / item.name)
                quant+=1
            case ".pdf":
                shutil.move(directory / item.name, Doc / item.name)
                quant+=1
            case ".zip" | ".rar":
                shutil.move(directory / item.name, Comp / item.name)
                quant+=1
            case ".mp3" | ".wav" :
                shutil.move(directory / item.name, video / item.name)
                quant+=1
            case ".mp4":
                shutil.move(directory / item.name, video / item.name)
                quant+=1
    return quant
