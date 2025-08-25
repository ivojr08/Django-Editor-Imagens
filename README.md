# Django Editor Imagens

Django Editor Imagens - trabalho referente a matéria Processamento de imagens 1



Editor de Imagens (Django + OpenCV)



Aplicação web para edição e processamento de imagens construída em Django.

Permite upload de arquivo ou captura pela webcam (getUserMedia) e aplica operações clássicas de PDI:



Ajustes geométricos: rotação, escala, cisalhamento (shear)



Ajustes de intensidade: brilho, contraste, gamma (potência), log



Filtros: negativo, tons de cinza, limiarização (threshold)



Operações lógicas (AND/OR/XOR entre imagens compatíveis)



Salvar/baixar a imagem resultante



Projeto desenvolvido para a disciplina de Processamento Digital de Imagens da pós em IA.



---Stack



Python 3.12+ (testado em 3.13)



Django 5.x



OpenCV-Python (cv2)



Pillow



NumPy



JavaScript getUserMedia (para webcam no navegador)



