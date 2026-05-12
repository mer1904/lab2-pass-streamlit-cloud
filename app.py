import streamlit as st
st.title("Cloud PaaS Demo")
st.write("Ứng dụng này được xây dựng bằng Python và Streamlit")
name = st.text_input("Nhập tên của bạn:")
if name:
    st.write("Xin chào! Chào mừng bạn đến với Cloud PaaS Demo.")
st.subheader("Ý nghĩa của cloud")
st.write("Khi triển khai lên ứng dụng trên cloud, bạn có thể truy cập ứng dụng của mình từ bất kỳ đâu có kết nối internet. bạn có thể chạy trên PaaS")