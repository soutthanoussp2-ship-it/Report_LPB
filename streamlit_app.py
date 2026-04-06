import streamlit as st
import pandas as pd
import requests
from io import StringIO

# 1. ໃສ່ File ID ຂອງທ່ານ (ຈາກ Google Drive)
FILE_ID = "15kVYy0716K-HTy3B4xE2U74-LZTX0BX_"

def get_data():
    # URL ສຳລັບ Download ໂດຍກົງ
    url = f'https://drive.google.com/uc?export=download&id={FILE_ID}'
    response = requests.get(url)
    return response.text

st.title("My Google Drive Dashboard")

try:
    data = get_data()
    
    # ສົມມຸດວ່າຂໍ້ມູນໃນ txt ເປັນແບບ: Name, Value
    # ເຊັ່ນ: Apple, 100
    df = pd.read_csv(StringIO(data), names=['Name', 'Value'])
    
    st.write("ຂໍ້ມູນຈາກໄຟລ໌ .txt:")
    st.dataframe(df) # ສະແດງຕາຕະລາງ

    st.bar_chart(df.set_index('Name')) # ສະແດງກຣາຟແທ່ງ

except Exception as e:
    st.error(f"Error: {e}")