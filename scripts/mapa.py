import numpy as np, matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from scipy.ndimage import gaussian_filter
from global_land_mask import globe

# calibração pelo print do Google Maps (pixel -> lat/lon)
P1, G1 = (789, 140), (-22.5082, -44.0934)   # Volta Redonda
P2, G2 = (922, 458), (-22.9304, -43.9083)   # Cais de Itacuruçá
def px2geo(x, y):
    lon = G1[1] + (x - P1[0]) * (G2[1] - G1[1]) / (P2[0] - P1[0])
    lat = G1[0] + (y - P1[1]) * (G2[0] - G1[0]) / (P2[1] - P1[1])
    return lat, lon

route_px = [(789,140),(800,170),(795,205),(820,200),(850,192),(875,195),(895,215),(915,235),
            (935,245),(945,262),(970,265),(990,270),(1010,280),(1040,295),(1062,318),(1055,345),
            (1030,365),(1010,385),(995,410),(985,440),(960,448),(940,455),(922,458)]
route = [px2geo(*p) for p in route_px]

LON0, LON1, LAT0, LAT1 = -44.26, -43.56, -22.42, -23.10
W = 900
K = W / (LON1 - LON0)
KY = K * 1.084
H = round((LAT0 - LAT1) * KY)
def xy(lat, lon): return ((lon - LON0) * K, (LAT0 - lat) * KY)

# costa real (máscara global ~1 km), suavizada
lons = np.linspace(LON0, LON1, 700); lats = np.linspace(LAT0, LAT1, 680)
LO, LA = np.meshgrid(lons, lats)
m = globe.is_land(LA, LO).astype(float)
m = gaussian_filter(m, 6)
cs = plt.contourf(lons, lats, m, levels=[0.5, 2])
paths = []
for P in cs.get_paths():
    parts=[]
    for (lo, la), c in P.iter_segments(simplify=False, curves=False):
        if c == 1: x,y=xy(la,lo); parts.append(f"M{x:.1f} {y:.1f}")
        elif c == 2: x,y=xy(la,lo); parts.append(f"L{x:.1f} {y:.1f}")
        elif c == 79: parts.append("Z")
    paths.append("".join(parts))

def d(points):
    p = [xy(*g) for g in points]
    return "M" + "L".join(f"{x:.1f} {y:.1f}" for x, y in p)

places = {
 "vr": (-22.5082, -44.0934), "pirai": px2geo(938,232), "sero": px2geo(1080,302),
 "itaguai": px2geo(1018,422), "cais": (-22.9304, -43.9083), "mang": px2geo(825,452),
 "bm": px2geo(712,165), "ilha": px2geo(921, 472), "jag": px2geo(908, 505),
}
out = {"W": W, "H": H, "land": paths, "route": d(route),
       "pts": {k: [round(v, 1) for v in xy(*g)] for k, g in places.items()}}
import json; print(json.dumps(out)[:400]); json.dump(out, open("/home/claude/viagem/gen/mapa.json", "w"))
