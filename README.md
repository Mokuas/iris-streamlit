# Iris Prediction App

Task 2 kodlarından hazırlanan PyCharm projesi. Docker aşaması daha sonra yapılacak.

## Dosyalar

- `app/app.py`: CodeF1 içeriğinden alınan Streamlit arayüzü.
- `train_model.py`: CodeF2 içeriğinden alınan eğitim ve değerlendirme kodu.
- `app/predict.py`: CodeF3 içeriğinden alınan model yükleme ve tahmin işlevi.
- `model.joblib`: Mevcut eğitilmiş model buraya konulmalı; model yoksa eğitim komutu oluşturur.

Model ve veri yolları proje klasörüne göre belirlenir. Eğitim kodu, varsa
`data/iris.csv` dosyasını kullanır. Yoksa scikit-learn ile birlikte gelen Iris
verisini kullanır; ayrıca veri indirmez. Eğitim algoritması ve veri bölme
ayarları gönderilen koddaki gibi korunmuştur.

## PyCharm üzerinden çalıştırma

1. Bu `Suml` klasörünü PyCharm'da aç.
2. Proje için yerel bir `.venv` Python ortamı seç veya oluştur.
3. PyCharm terminalinde aşağıdaki komutları bu proje ortamıyla çalıştır.
   Paketleri global Python ortamına kurma.

```powershell
python -m pip install streamlit scikit-learn joblib
```

Önceki çalışmadan kalan `model.joblib` varsa proje köküne kopyala. Yoksa bir kez:

```powershell
python train_model.py
```

Arayüzü başlat:

```powershell
python -m streamlit run app/app.py
```

Tarayıcıda `http://localhost:8501` adresini aç. Örnek ölçümler:
`5.1`, `3.5`, `1.4`, `0.2`. Predict düğmesine basarak sonucu kontrol et.

Docker aşamasında, çalışan proje ortamındaki paket sürümleri kaydedilecek;
`Dockerfile`, sürümleri sabitlenmiş `requirements.txt` ve `.dockerignore`
hazırlanacak. Modelin Docker içinde yeniden eğitilmesi gerekmeyecek.
