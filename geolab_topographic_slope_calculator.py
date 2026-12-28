import math
def slope(rise_m,run_m):
    pct=rise_m/run_m*100; angle=math.degrees(math.atan(rise_m/run_m))
    kind="flat" if pct<3 else ("gentle" if pct<8 else ("moderate hill" if pct<15 else ("steep" if pct<30 else "very steep/cliff-like")))
    print(f"Rise {rise_m} m over {run_m} m: {pct:.1f}% grade, {angle:.1f} degrees, {kind}")
def main():
    slope(10,500); slope(50,500); slope(200,1000); slope(500,1000); slope(100,100)
    print("Highway grades are usually kept under ~6%; railway under ~2%.")
if __name__=="__main__": main()
