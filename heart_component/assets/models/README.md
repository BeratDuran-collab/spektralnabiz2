# Anatomik kalp model dosyaları

Bu klasör, Zeta BioCore 3D görüntüleyicisinin yerel GLB varlıklarını tutar. Uygulama önce aşağıdaki yerel dosyaları kullanır; dosyalar yoksa kaynak sağlayıcının CDN'sinden yüklemeyi dener.

| Yerel dosya adı | İçerik | Kaynak / lisans |
|---|---|---|
| `sn-heart-surface.glb` | Dış anatomi; atriyum/ventrikül formu, aort ve ana venler, yüzey koroner dalları. 18.534 üçgen, yaklaşık 1,8 MB. | [Mint – Anatomical Human Heart](https://mint.gg/free-3d-models/anatomical-human-heart), CC0 1.0. [Doğrudan GLB](https://cdn.mint.gg/owned-artifacts/8d176044750daa7a9674dc01a416e8e50bc4294d2c99ee1c87c2587ec9d1dae9) |
| `sn-heart-cross-section.glb` | İç kesit öğretim modeli; kesit yüzeyinde iki odacığı ve büyük damar bağlantılarını gösterir. 19.710 üçgen, yaklaşık 1,4 MB. | [Mint – Heart Cross Section Model](https://mint.gg/free-3d-models/heart-cross-section-model), CC0 1.0. [Doğrudan GLB](https://cdn.mint.gg/owned-artifacts/50f62b18db3b3c88de3d770f25ac186a7f8b7e9f612c83cb053cda8106b1c861) |
| `sn-heart-high-detail.glb` | Dış yüzey odaklı yüksek detay modeli; koroner damar ağını içerir. 800.000 üçgen, 4K doku, yaklaşık 26 MB. | [Grab3D – Human Heart](https://grab3d.com/models/anatomy/human-heart/), sayfada CC0 olarak sunuluyor. [Doğrudan GLB](https://grab3d.com/dl/human-heart/human-heart.glb) |

## Kurulum

1. Yukarıdaki kaynaklardan GLB dosyalarını indirin.
2. Dosyaları tabloya yazılan adlarla bu klasöre kopyalayın.
3. Uygulamayı yeniden başlatın. Yerel dosyalar mevcutsa dış CDN yedeği yerine onlar yüklenir.

## Anatomik kapsam sınırlaması

Kaynak modeller eğitim/görselleştirme varlıklarıdır; klinik anatomi doğrulaması yapılmış mühendislik modelleri değildir. Dış modelin tek gövdeli, orta ayrıntılı ağı; Grab3D seçeneğinin de dış yüzeyi hedeflemesi nedeniyle kaynaklarda **mikroskobik kılcal damar ağı, tüm koroner ven dalları veya dört odacığın tamamını tek model içinde ayrılabilir katmanlar olarak gösterme** garantisi yoktur. İç kesit ayrı bir model olarak sunulur. Eksik anatomik yapılar varmış gibi etiketlenmez.
