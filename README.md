# İki Kaplumbağa Launch Dosyası (launch_py)

Tek bir launch dosyasıyla **iki turtlesim** simülatörünü ayrı namespace'lerde (`kt1`, `kt2`) başlatan ve her birini farklı parametreli `daire_param` düğümüyle daire çizdiren ROS2 (Python) paketi.

## Yapı

| Dosya | Görev |
|-------|-------|
| `launch_py/daire_param.py` | `turtle1/cmd_vel`'e sabit hız yayınlayıp daire çizdiren parametreli düğüm |
| `launch/iki_kaplumbaga.launch.py` | İki namespace'i ve düğümleri ayağa kaldıran launch dosyası |
| `config/daire_params.yaml` | Bonus: parametrelerin okunduğu YAML |

## Mantık

- **Namespace:** `turtlesim_node` iki kez, `kt1` ve `kt2` namespace'leriyle başlatılır → topic'ler `/kt1/turtle1/cmd_vel` ve `/kt2/turtle1/cmd_vel` olur. İki kaplumbağa birbirine karışmadan çalışır.
- **daire_param:** Sabit `lineer_hiz` ve `acisal_hiz` yayınlar; daire yarıçapı = `lineer_hiz / acisal_hiz`. Topic göreceli (`turtle1/cmd_vel`) olduğu için düğümün namespace'ine otomatik girer.
- **Argümanlar:** Her kaplumbağanın dönüş hızı komut satırından gelir → `hiz1` (kt1), `hiz2` (kt2).
- **Bonus (YAML):** `lineer_hiz` değeri `config/daire_params.yaml`'den okunur. `acisal_hiz` ise argümandan gelip YAML'deki değeri **ezer** — yani "YAML varsayılan + komut satırı override" deseni.

> Varsayılanlarla `kt1` yarıçapı `2.0/1.0 = 2`, `kt2` yarıçapı `2.0/2.0 = 1` olur; iki farklı boyutta daire görürsün.

## Derleme

```bash
cd ~/ros2_ws
colcon build --packages-select launch_py
source install/setup.bash
```

## Çalıştırma

**Varsayılan hızlarla:**
```bash
ros2 launch launch_py iki_kaplumbaga.launch.py
```

**Hızları komut satırından vererek:**
```bash
ros2 launch launch_py iki_kaplumbaga.launch.py hiz1:=1.5 hiz2:=3.0
```

İki turtlesim penceresi açılır ve kaplumbağalar farklı yarıçaplı daireler çizer.

## Doğrulama — rqt_graph

Başka bir terminalde:
```bash
rqt_graph
```
Grafikte iki ayrı küme görünür:
```
/kt1/daire_param  ──►  /kt1/turtle1/cmd_vel  ──►  /kt1/sim
/kt2/daire_param  ──►  /kt2/turtle1/cmd_vel  ──►  /kt2/sim
```

## Ekran görüntüsü

<!-- rqt_graph çıktısının ekran görüntüsünü buraya ekleyin -->
![rqt_graph](docs/rqt_graph.png)
