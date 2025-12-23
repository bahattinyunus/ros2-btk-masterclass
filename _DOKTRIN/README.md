# 🛰 ROS2 Operasyonel Doktrin

Bu bölüm, robotik sistemlerin geliştirilmesi ve sahaya sürülmesi süreçlerindeki altın kuralları ve standartları içerir.

## 1. Düğüm Tasarımı (Node Design)
- **Lifecycle Nodes:** Kritik kritik düğümler (sensörler, kontrolcüler) mutlaka Lifecycle yönetimine sahip olmalıdır.
- **Async Execution:** Bloklayıcı işlemler (dosya okuma, ağ isteği) ana executor'ı durdurmamalı, async callback grupları kullanılmalıdır.

## 2. Haberleşme Protokolleri
- **QoS Ayarları:** 
  - Sensör verileri için: `SensorDataQoS` (Best effort, Reliability: Volatile).
  - Parametre güncellemeleri için: `ParametersQoS` (Reliable, Durable).
- **Interface Standartları:** Custom mesaj tipleri `ros2_btk_interfaces` paketi altında merkezi olarak tanımlanmalı, paketler arası bağımlılık en aza indirilmelidir.

## 3. Güvenlik ve Hata Yönetimi
- **Watchdog Mimari:** Kritik otonomi düğümleri birbirini denetlemeli, bir düğüm çöktüğünde sistem "Safe State" moduna geçmelidir.
- **Loglama:** LOG_INFO sadece kritik durumlar için, LOG_DEBUG ise geliştirme süreci için kullanılmalıdır.

---
*Bu doktrin, profesyonel robotik operasyonlarının temelini oluşturur.*
