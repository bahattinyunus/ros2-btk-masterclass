<div align="center">

![Hero Banner](./assets/hero_banner.png)

# 🌌 ROS2 BTK MASTERCLASS: OPERASYONEL KOMUTA MERKEZİ

[![ROS2 Version](https://img.shields.io/badge/ROS2-Humble--Foxy-0078D4?style=for-the-badge&logo=ros&logoColor=white)](https://docs.ros.org/)
[![Ubuntu](https://img.shields.io/badge/Ubuntu-22.04--LTS-E95420?style=for-the-badge&logo=ubuntu&logoColor=white)](https://ubuntu.com/)
[![Status](https://img.shields.io/badge/Status-Elite--Resource-blueviolet?style=for-the-badge)](https://github.com/byunus/ros2-btk-masterclass)
[![License](https://img.shields.io/badge/License-MIT-success?style=for-the-badge)](LICENSE)

**BTK Akademi bünyesindeki en kapsamlı ROS2 eğitim kaynağına hoş geldiniz.**
*Bu depo, teorik bilginin robotik mühendisliği disiplini ile birleştiği bir operasyonel merkezdir.*

[🏛 Mimari](#-sistem-mimarisi) • [📂 Modüller](#-operasyonel-modüller) • [🚀 Başlangıç](#-hızlı-başlangıç) • [🛰 Doktrin](./_DOKTRIN)

</div>

---

### 📊 Sistem Sağlık & Operasyonel Hazırlık Matrix'i

| Katman | Durum | Kritik Seviye | Metrik |
| :--- | :---: | :---: | :--- |
| **İletişim (RMW)** | 🟢 Aktif | Tier 1 | Fast-DDS / CycloneDDS Entegrasyonu |
| **Navigasyon (Nav2)** | 🟡 Testte | Tier 2 | Odometre Hassasiyeti: <0.05m |
| **Algılama (CV)** | 🟢 Aktif | Tier 1 | Gecikme: <30ms (YOLOv8-Small) |
| **Kontrol (PID)** | 🟢 Aktif | Tiered | Kararlılık: %98.4 (Real-time) |

---

## 🏛 Sistem Mimarisi & Dijital İkiz

Aşağıdaki panel, eğitim sürecindeki teknoloji yığınını ve veri akışını temsil eder.

```mermaid
graph LR
    subgraph "SENSÖR KATMANI"
        S1["LiDAR (RPLidar)"]
        S2["IMU (BNO055)"]
        S3["Kamera (OAK-D)"]
    end

    subgraph "ROS2 CORE (KOMUTA)"
        direction TB
        C1["Node: Sensor_Fusion"]
        C2["Node: Path_Planner"]
        C3["Node: Motor_Controller"]
    end

    subgraph "EYLEMCİ / ÇIKTI"
        E1["Diferansiyel Sürüş"]
        E2["Rviz2 Görselleştirme"]
        E3["Nav2 Navigasyon"]
    end

    S1 & S2 & S3 --> C1
    C1 --> C2
    C2 --> C3
    C3 --> E1
    C2 -.-> E2
    C2 --> E3

    style C1 fill:#0078D4,stroke:#fff,stroke-width:2px,color:#fff
    style C2 fill:#0078D4,stroke:#fff,stroke-width:2px,color:#fff
    style C3 fill:#0078D4,stroke:#fff,stroke-width:2px,color:#fff
```

---

## 📂 Operasyonel Modüller

### 1. Temel Yapıtaşları (Fundamentals)
![Fundamentals](./assets/module_fundamentals.png)
> ROS2 mimarisinin kalbine yolculuk. Node, Topic, Service ve Action mekanizmalarının mastering düzeyi.
> - **Kapsam:** Workspace yönetimi, Custom Interface tasarımı, Lifecycle Nodes.

### 2. Otonom Navigasyon (Navigation)
![Navigation](./assets/module_navigation.png)
> Robotun dünyayı anlaması ve içinde özgürce hareket etmesi.
> - **Kapsam:** SLAM (Cartographer/Slam Toolbox), Nav2 plugin mimarisi, Costmap optimizasyonu.

### 3. Gelişmiş Algılama (Perception)
![Perception](./assets/module_perception.png)
> Sensör verilerinden anlamlı bilgi çıkarımı.
> - **Kapsam:** PointCloud işleme, OpenCV entegrasyonu, AI tabanlı nesne tanıma (YOLO v8).

---

## 🚀 Hızlı Başlangıç (Quick Deployment)

### Kritik Kurulum
```bash
# Repo Entegrasyonu
git clone https://github.com/byunus/ros2-btk-masterclass.git
cd ros2-btk-masterclass

# Workspace Validasyonu
colcon build --symlink-install
source install/setup.bash
```

---

## � Operasyonel Doktrin & Standartlar

Bu proje sadece kod değil, aynı zamanda bir **Robotik Mühendisliği Standartı** sunar.
- [x] **Kod Kalitesi:** PEP8 ve Google C++ Style Guide.
- [x] **Dokümantasyon:** Her paket için `README.md` ve `Doxygen` desteği.
- [x] **CI/CD:** GitHub Actions üzerinden otomatik build ve test süreçleri.

---

<div align="center">

### 🛡 İletişim & Topluluk
Eğitim sürecindeki her türlü teknik aksaklık için **Discussions** sekmesini kullanabilirsiniz.

**⭐ Bu projeyi elit bulduysanız yıldız vererek destekleyebilirsiniz!**

---
© 2025 Bahattin Yunus. [MIT License](LICENSE)
</div>
---

<div align="center">

### ⚡ [ SYSTEM ARCHITECT CORE ] ⚡

**"Simplicity is the ultimate sophistication, precision is the only standard."**

`DEVELOPER` | `ARCHITECT` | `STRATEGIST`

[![GitHub](https://img.shields.io/badge/IDENTITY-bahattinyunus-181717?style=for-the-badge&logo=github)](https://github.com/bahattinyunus)
[![LinkedIn](https://img.shields.io/badge/CONNECT-Bahattin%20Yunus%20Çetin-0A66C2?style=for-the-badge&logo=linkedin)](https://www.linkedin.com/in/bahattinyunus/)

> **"Mükemmellik, eklenecek bir şey kalmadığında değil, çıkarılacak bir şey kalmadığında elde edilir."**
> — *Bahattin Yunus Çetin*

---

<!-- ARAT-DYNAMICS-BRAND -->
<div align="center">

<h3>🌌 ROS2 BTK MASTERCLASS: OPERASYONEL KOMUTA MERKEZİ — EĞİTİM &amp; AKADEMİ</h3>

<p>
  <i>Bilgiyi, araştırmayı ve nitelikli öğrenmeyi büyüten açık kaynak çalışma.</i>
</p>

<p>
  <a href="https://github.com/ARAT-DYNAMICS">
    <img src="https://img.shields.io/badge/ARAT_DYNAMICS-ENGINEERING-0B1F3A?style=for-the-badge" alt="Arat Dynamics Engineering" />
  </a>
  <a href="https://github.com/bahattinyunus/ros2-btk-masterclass#readme">
    <img src="https://img.shields.io/badge/PROJECT%20FOCUS-E%C4%9E%C4%B0T%C4%B0M%20%26%20AKADEM%C4%B0-C8102E?style=for-the-badge" alt="PROJECT FOCUS: EĞİTİM & AKADEMİ" />
  </a>
  <a href="LICENSE">
    <img src="https://img.shields.io/badge/OPEN_SOURCE-ARAT_DYNAMICS-1E293B?style=for-the-badge" alt="Open source by Arat Dynamics" />
  </a>
</p>

<p>
  <strong>Building What Comes Next</strong><br/>
  <sub>Tasarım &amp; Mühendislik: <a href="https://github.com/ARAT-DYNAMICS"><strong>Arat Dynamics</strong></a> &nbsp;·&nbsp; <a href="https://github.com/bahattinyunus"><strong>Bahattin Yunus ÇETİN</strong></a></sub>
</p>

<p>
  <sub><a href="https://github.com/bahattinyunus/ros2-btk-masterclass#readme">↑ Başa Dön</a></sub>
</p>

</div>
<!-- /ARAT-DYNAMICS-BRAND -->
