import streamlit as st

st.set_page_config(page_title='Vương quốc mô hình', page_icon=':sparkles:')

if 'submitted_bill' not in st.session_state:
    st.session_state.submitted_bill = None

with st.sidebar:
	st.title('🛒Vương quốc mô hình')
	st.header('Chào mừng bạn đến Vương quốc mô hình!')

	# Giả định 'hinh1.jpg' là hình ảnh giới thiệu
	st.image('hinh1.jpg') 
	
	st.write('Khám phá thế giới mô hình đỉnh cao tại Vương quốc mô hình! 👑✨ Nơi đây quy tụ các mô hình nhân vật hoạt hình chất lượng 💪, luôn được làm mới 🔄. Chúng tôi cam kết mang đến sự hài lòng tuyệt đối ✅ và dịch vụ đẳng cấp ⭐. Hãy ghé thăm 🛍️ và tìm kiếm mô hình yêu thích của bạn ngay hôm nay! 🔥')
	st.write('🏠Địa chỉ của hàng: 108 Hoàng Hoa Thám, P.12, Q.Tân Bình, Thành phố Hồ Chí Minh')
	st.write('📱Điện thoại liên hệ: 0999333123')

st.title('🛒Vương quốc mô hình')

col1, col2, col3 = st.columns(3)

with col1:
	b1 = st.button('Dragon Ball')
with col2:
	b2 = st.button('Naruto')
with col3:
	b3 = st.button('One Piece')

if b1:
	st.header('Danh sách mô hình Dragon Ball')
	col4, col5, col6 = st.columns(3)
	with col4:
		st.image('hinh2.jpg',
				 caption='Goku Ultra Instinct - Mã số: 001')
	with col5:
		st.image('hinh3.jpg',
				 caption='Vegeta Super Saiyan - Mã số: 002')
	with col6:
		st.image('hinh4.jpg', caption='Picolo - Mã số: 003')

if b2:
	st.header('Danh sách mô hình Naruto')
	col4, col5, col6 = st.columns(3)
	with col4:
		st.image('hinh5.jpg', caption='Uzumaki Naruto - Mã số: 001')
	with col5:
		st.image('hinh6.jpg', caption='Uchiha Sasuke - Mã số: 002')
	with col6:
		st.image('hinh7.jpg', caption='Hatake Kakashi - Mã số: 003')

if b3:
	st.header('Danh sách mô hình One Piece')
	col4, col5, col6 = st.columns(3)
	with col4:
		st.image('hinh8.jpg', caption='Monkey D. Luffy - Mã số: 001')
	with col5:
		st.image('hinh9.jpg', caption='Roronoa Zoro - Mã số: 002')
	with col6:
		st.image('hinh10.jpg', caption='Vinsmoke Sanji - Mã số: 003')
        

st.header('Đặt hàng')
with st.form('Đơn đặt hàng'):
	
	topics = ('Dragon Ball', 'Naruto', 'One Piece')
	option_topic = st.selectbox('Chủ đề mô hình', topics)
	
	codes = ('001', '002', '003')
	option_code = st.selectbox('Mã số mô hình', codes)
	
	nums = st.slider('Số lượng bạn muốn đặt:', 0, 10, 0)
	
	name = st.text_input('Họ và tên')
	phone = st.text_input('Số điện thoại nhà riêng')
	address = st.text_input('Địa chỉ giao hàng')
	
	bill = {'Loại mô hình': option_topic, 
            'Mã số': option_code, 
            'Số lượng': nums, 
            'Họ tên khách hàng': name, 
            'Số điện thoại liên hệ': phone, 
            'Địa chỉ giao hàng': address}
            
	submitted = st.form_submit_button("Xác nhận")
	
	if submitted:
		st.session_state.submitted_bill = bill


if st.session_state.submitted_bill is not None:
    
    current_bill = st.session_state.submitted_bill
    
    st.header('Bạn đã chọn:')
    for x, y in current_bill.items():
        st.write(f"**{x}**: {y}")

    st.success('Đơn hàng của bạn đã được ghi nhận. Chúng tôi sẽ liên hệ lại sớm nhất!')

    ans = ''
    for x in current_bill:
        ans += str(x) + ': ' + str(current_bill[x]) + '\n'
        
    st.download_button(
        label='⬇️Tải về Hóa đơn (.txt)', 
        data=ans,
        file_name='hoa_don_vuong_quoc_mo_hinh.txt',
        mime='text/plain'
    )