# Organizador de Pastas

O **Organizador de Pastas** é uma ferramenta desktop desenvolvida em Python que automatiza a organização de arquivos em um diretório escolhido. Ele varre a pasta de origem, identifica as extensões dos arquivos e os move para pastas categorizadas (como Imagens, Documentos, Vídeos, etc.).

A aplicação possui uma interface gráfica amigável construída com `Tkinter`, permitindo customizar as categorias e simular a organização antes de mover os arquivos de fato.

---

## 🚀 Funcionalidades

- **Interface Gráfica (GUI):** Seleção de pastas de forma visual e intuitiva.
- **Modo Simulação:** Permite visualizar o que será feito antes de realizar qualquer alteração real nos arquivos.
- **Gerenciamento de Categorias:** Adicione, remova, atualize extensões ou desabilite categorias específicas em tempo de execução.
- **Histórico em Tempo Real (Log):** Acompanhe o progresso da organização diretamente na tela.

---

## 📁 Estrutura do Projeto

O projeto é dividido em dois módulos principais para separar a interface da lógica de negócios:

* **`organizador_plc.py`:** Contém a interface gráfica (GUI) feita em Tkinter, gerenciamento de estados e tratamento de eventos do usuário.
* **`organizador_core.py`:** Contém a lógica pura de backend responsável por escanear o diretório, validar caminhos e mover os arquivos.

---

## 🛠️ Como Instalar e Executar

### Pré-requisitos
Você precisará do **Python 3.x** instalado em sua máquina.

### Passos para Execução do Código Fonte
1. Clone este repositório:
   ```bash
   git clone [https://github.com/SEU-USUARIO/Organizador-de-Pastas.git](https://github.com/SEU-USUARIO/Organizador-de-Pastas.git)
Navegue até a pasta do projeto:Bashcd Organizador-de-Pastas

Execute o aplicativo:Bashpython organizador_plc.py

📦 Como Gerar o Executável (.exe)Se você deseja compilar o projeto para rodar diretamente no Windows como um aplicativo independente (sem precisar do Python instalado), você pode usar o PyInstaller.Execute os seguintes comandos no seu terminal:Bash# 1. 
Instale o PyInstaller via pip

pip install pyinstaller

# 2. Gere o arquivo executável standalone e sem console de prompt de comando

pyinstaller --onefile --windowed --name "OrganizadorPLC" --hidden-import tkinter --hidden-import re --hidden-import shutil organizador_plc.py

O arquivo gerado estará disponível dentro da pasta dist/ com o nome OrganizadorPLC.exe. 

📝 Categorias Padrão Suportadas
Categoria
Extensões 
SuportadasImagens.jpg, .jpeg, .png, .gif, .svg
Documentos.pdf, .docx, .txt, .xlsx, .pptx
Vídeos.mp4, .mkv, .avi
Compactados.zip, .rar, .7z
Executáveis.exe, .msi