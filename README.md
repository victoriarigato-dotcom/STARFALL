# STARFALL - Sobrevivencia Espacial

Demo 2D em Python/Pygame.

## Controles
- WASD ou setas: mover a nave
- Espaço: disparar
- Enter: iniciar no menu
- R: reiniciar na tela final
- Esc: voltar ao menu na tela final

## Instalar e executar
```bash
python -m pip install -r requirements.txt
python main.py
```

## Compilar no Windows
Abra o CMD dentro da pasta STARFALL:
```bash
python -m pip install pygame pyinstaller
pyinstaller --onefile --windowed --name STARFALL main.py
```
O executável estará em `dist/STARFALL.exe`. Este jogo desenha os elementos com o Pygame, portanto não necessita de uma pasta externa de imagens ou sons.

## Entrega
Compacte o executável e (opcionalmente) a pasta do código-fonte em um ZIP. Para compilar para Windows, execute o comando em uma máquina Windows.
