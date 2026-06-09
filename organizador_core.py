from pathlib import Path



DEFAULT_MAPA_EXTENSOES = {
            "Imagens": [".jpg", ".jpeg", ".png", ".gif", ".svg"],
            "Documentos": [".pdf", ".docx", ".txt", ".xlsx", ".pptx"],
            "Videos": [".mp4", ".mkv", ".avi"],
            "Compactados": [".zip", ".rar", ".7z"],
            "Executaveis": [".exe", ".msi"]
        }



def organizar(caminho_origem, mapa_extensoes, modo_simulacao=True, callback=None, categorias_habilitadas=None):
    """
    categorias_habilitadas: dict { categoria: bool } or None (all enabled)
    """

    if categorias_habilitadas is None:
        categorias_habilitadas = {cat: True for cat in mapa_extensoes}


    for categoria, enable in categorias_habilitadas.items():
        if enable:
            pasta_categoria = caminho_origem / categoria
            pasta_categoria.mkdir(exist_ok=True, parents=True)
            if callback:
                callback(f"Criada/verificada pasta: {categoria}")
        else:
            if callback:
                callback(f"Categoria desabilitada: {categoria} (pasta não criada, arquivos ignorados)")
        
        
            
    for arquivo in caminho_origem.iterdir():
        if arquivo.is_file():
            extensao = arquivo.suffix.lower()
            movido = False
            for categoria, lista in mapa_extensoes.items():
                if  extensao in lista and categorias_habilitadas.get(categoria, True):
                    pasta_destino = caminho_origem / categoria
                    caminho_final = pasta_destino / arquivo.name
                    if not modo_simulacao :
                        arquivo.rename(caminho_final)
                        if callback:
                            callback(f"Movido: {arquivo.name} -> {categoria}/")
                    else:
                        #print(f"[SIMULAÇÃO] Moveria {arquivo.name} para {pasta_destino}")
                        mensagem = f"[SIMULAÇÃO] Moveria {arquivo.name} para {pasta_destino}"
                        if callback: callback(mensagem)
                    movido = True
                    break
if __name__ == "__main__":
    downloads = Path('C:/Users/vhbri/Downloads')
    organizar(downloads, DEFAULT_MAPA_EXTENSOES, modo_simulacao=True)
    
    

    