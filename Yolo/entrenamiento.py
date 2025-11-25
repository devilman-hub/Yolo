from ultralytics import YOLO

def entrenar():
    model = YOLO('yolo11m.pt')
    results = model.train(
        data = 'data.yaml',
        epochs = 50,
        imgsz = 640,
        batch = 8,
        name = 'personas_perros_gatos',
        patience = 20,
        save = True, #Que guarde el Modelo.
        pretrained = True, #Pesos preentrenados antes que ya tienen modelo.
        optimizer = 'AdamW',
        lr0 = 0.001, #Tasa de Entrenamiento.
        verbose = True, #Barrita de completado.
        argument = True,
        hsv_h = 0.015, #Matiz de Grises
        hsv_s = 0.7, #Saturación
        hsv_v = 0.4, #Brillo
        degrees = 10.0,
        traslate = 0.1,
        scale = 0.5,
        flipr = 0.5
    )
    
    return model

modelo = entrenar()