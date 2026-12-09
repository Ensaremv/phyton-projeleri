import numpy as np
import matplotlib.pyplot as plt


def rk4_adim(f, x, y, h):
    """Dördüncü mertebe Runge-Kutta (RK4) tek adım entegrasyonu."""
    k1 = f(x, y)
    k2 = f(x + 0.5 * h, y + 0.5 * h * k1)
    k3 = f(x + 0.5 * h, y + 0.5 * h * k2)
    k4 = f(x + h, y + h * k3)
    return y + (h / 6.0) * (k1 + 2.0 * k2 + 2.0 * k3 + k4)


def integral_egrisi_hesapla(f, x0, y0, x_hedef, h, y_min, y_max):
    """Başlangıç noktasından (x0, y0) hedef x sınırına kadar RK4 eğrisi üretir."""
    xs, ys = [float(x0)], [float(y0)]
    x, y = float(x0), float(y0)
    yon = 1.0 if x_hedef >= x0 else -1.0
    adim = yon * abs(h)

    while (yon > 0 and x + adim <= x_hedef + 1e-12) or (
        yon < 0 and x + adim >= x_hedef - 1e-12
    ):
        y_yeni = rk4_adim(f, x, y, adim)
        if not np.isfinite(y_yeni) or y_yeni < y_min or y_yeni > y_max:
            break
        x = x + adim
        y = y_yeni
        xs.append(x)
        ys.append(y)

    return np.array(xs), np.array(ys)


def yon_alani_ciz(
    f,
    x_aralik,
    y_aralik,
    nx=25,
    ny=25,
    baslangic_noktalari=None,
    h=0.05,
    cikti_dosyasi="yon_alani.png",
):
    """Normalize edilmiş yön alanını ve RK4 integral eğrilerini çizer ve kaydeder."""
    x_min, x_max = x_aralik
    y_min, y_max = y_aralik

    x_ekseni = np.linspace(x_min, x_max, nx)
    y_ekseni = np.linspace(y_min, y_max, ny)
    X, Y = np.meshgrid(x_ekseni, y_ekseni)

    M = f(X, Y)
    norm = np.sqrt(1.0 + M**2)
    Ux = 1.0 / norm
    Uy = M / norm

    fig, ax = plt.subplots(figsize=(8, 5.5))
    ax.quiver(
        X,
        Y,
        Ux,
        Uy,
        angles="xy",
        scale_units="xy",
        pivot="mid",
        color="#0f766e",
        alpha=0.85,
        label="Yön Alanı (Birim Teğet)",
    )

    if baslangic_noktalari:
        for x0, y0 in baslangic_noktalari:
            xi, yi = integral_egrisi_hesapla(f, x0, y0, x_max, h, y_min, y_max)
            xg, yg = integral_egrisi_hesapla(f, x0, y0, x_min, h, y_min, y_max)
            x_tam = np.concatenate([xg[::-1][:-1], xi])
            y_tam = np.concatenate([yg[::-1][:-1], yi])
            ax.plot(x_tam, y_tam, linewidth=2.2, label=f"Çözüm ({x0}, {y0})")

    ax.set_xlim(x_min, x_max)
    ax.set_ylim(y_min, y_max)
    ax.set_xlabel("x")
    ax.set_ylabel("y")
    ax.set_title("Yön Alanı ve RK4 İntegral Eğrileri")
    ax.grid(True, linestyle="--", alpha=0.3)
    ax.legend(loc="best")

    plt.tight_layout()
    plt.savefig(cikti_dosyasi, dpi=200)
    plt.close(fig)
    print(f"Grafik '{cikti_dosyasi}' olarak kaydedildi.")


if __name__ == "__main__":
    # Örnek 1: Newton Soğuma Yasası -> dy/dx = -0.20 * (y - 25)
    f_newton = lambda x, y: -0.20 * (y - 25.0)
    yon_alani_ciz(
        f=f_newton,
        x_aralik=(0, 20),
        y_aralik=(0, 100),
        nx=22,
        ny=22,
        baslangic_noktalari=[(0, 95), (0, 60), (0, 5)],
        h=0.1,
        cikti_dosyasi="yon_alani.png",
    )
