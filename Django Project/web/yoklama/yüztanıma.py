import cv2
import numpy as np
from django.db import connection
from PIL import Image
import io

def run_face_recognition():
  
    cap = cv2.VideoCapture(0, cv2.CAP_DSHOW)  
    if not cap.isOpened():
        print("Kamera açılamadı. Lütfen cihazınızı kontrol edin.")
        return None

    print("Kamera başarıyla açıldı. Görüntü alınıyor...")

  
    while True:
        ret, frame = cap.read()
        if not ret:
            print("Kameradan görüntü alınamadı. Bekleniyor...")
            continue

        cv2.imshow("Kamera Testi", frame)

       
        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

    print("Kamera testi tamamlandı. Yüz tanıma işlemi başlatılıyor...")
    cv2.destroyAllWindows()  # Kamera test penceresini kapat

    face_default = cv2.CascadeClassifier(
        r'C:\Users\pc\Desktop\Django Project\web\static\pages\algoritma.xml\haarcascade_frontalface_default (5).xml'
    )

    if face_default.empty():
        print("Cascade Classifier yüklenemedi. Lütfen dosya yolunu kontrol edin.")
        return None

   
    try:
        recognizer = cv2.face.LBPHFaceRecognizer_create()
    except AttributeError:
        print("LBPHFaceRecognizer_create mevcut değil. Lütfen opencv-contrib-python paketini yükleyin.")
        cap.release()
        return None

 
    def fetch_student_photos():
        query = "SELECT ogrenci_id, fotograf FROM pages_ogrencifotograf"
        with connection.cursor() as cursor:
            cursor.execute(query)
            rows = cursor.fetchall()

        photos = []
        for row in rows:
            ogrenci_id, fotograf = row
            try:
                # Fotoğrafın dosya yolunu tam yol olarak birleştir
                full_path = f"C:/Users/pc/Desktop/Django Project/web/media/{fotograf}"
                image = cv2.imread(full_path)
                if image is None:
                    print(f"Fotoğraf dosyası okunamadı: {full_path}")
                    continue
                photos.append((int(ogrenci_id), image))
            except Exception as e:
                print(f"Fotoğraf işleme hatası (ogrenci_id={ogrenci_id}): {e}")
        return photos

    
    reference_images = fetch_student_photos()
    if not reference_images:
        print("Veritabanından fotoğraf yüklenemedi.")
        cap.release()
        return None

    
    training_faces = []
    labels = []

    for ogrenci_id, ref_image in reference_images:
        try:
            gray = cv2.cvtColor(ref_image, cv2.COLOR_BGR2GRAY)
            faces = face_default.detectMultiScale(gray, scaleFactor=1.1, minNeighbors=5)
            for (x, y, w, h) in faces:
                face = cv2.resize(gray[y:y+h, x:x+w], (100, 100))
                training_faces.append(face)
                labels.append(ogrenci_id)
        except Exception as e:
            print(f"Yüz tanıma sırasında hata oluştu (ogrenci_id={ogrenci_id}): {e}")

   
    if not training_faces:
        print("Hiçbir referans yüz algılanamadı.")
        cap.release()
        return None

   
    try:
        recognizer.train(np.array(training_faces, dtype='uint8'), np.array(labels, dtype='int32'))
    except Exception as e:
        print(f"Eğitim sırasında hata oluştu: {e}")
        cap.release()
        return None

    print("Eğitim tamamlandı. Yüz tanıma başlıyor...")

   
    while True:
        ret, frame = cap.read()
        if not ret:
            print("Kameradan görüntü alınamadı.")
            continue

        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        faces = face_default.detectMultiScale(gray, scaleFactor=1.1, minNeighbors=5)

        for (x, y, w, h) in faces:
            detected_face = cv2.resize(gray[y:y+h, x:x+w], (100, 100))
            label, confidence = recognizer.predict(detected_face)

            if confidence < 80:
                print(f"Tanınan kişi ID: {label}, Güven: {confidence}")
                cap.release()
                cv2.destroyAllWindows()
                return label

        
        cv2.imshow("Yüz Tanıma", frame)

      
        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

    cap.release()
    cv2.destroyAllWindows()
    print("Yüz tanıma tamamlanamadı.")
    return None
