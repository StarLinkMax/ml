#central tendency and measure of dispersion
import statistics as st
import numpy as np
data=np.random.randint(1,100,size=50,dtype=int)
print(f"Dataset:{data}")

st_mean=st.mean(data)
st_median=st.median(data)
st_mode=st.mode(data)

print("central tendency theorem")
print(f"mean:{st_mean:.2f}")
print(f"median:{st_median}")
print(f"mode:{st_mode}")

var=np.var(data)
stdev=np.std(data)
print("measure of dispersion")
print(f"variance:{var}")
print(f"standarddeviation:{stdev}")
