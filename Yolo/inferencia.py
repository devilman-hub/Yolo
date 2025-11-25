from ultralytics import YOLO

model = YOLO('./runs/detect/personas_perros_gatos/weights/best.pt')

resultado = model('https://media.cnn.com/api/v1/images/stellar/prod/cnne-1172206-two-labradors-sitting-on-autumn-meadow.jpeg?q=w_1160,c_fill/f_webp', conf = 0.4)

personas = 0
perros = 0
gatos = 0

for box in resultado[0].boxes:
    clase = resultado[0].names[int(box.cls[0])]
    if clase == 'Persona':
        personas+=1
    elif clase == 'Perro':
        perros+=1
    elif clase == 'Gato':
        gatos+=1
        
print(f"Se encontró: {personas} personas, {perros} perros, y {gatos} gatos.")
        
        