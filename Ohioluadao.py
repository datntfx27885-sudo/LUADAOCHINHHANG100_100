import streamlit as st

st.set_page_config(page_title='Web lừa đảo', page_icon='🤑')

with st.sidebar:
    st.title('Web lừa đảo chính hãng')
    st.image('py4.12/lua_dao.webp', caption='>:)')
    st.header('Chào mừng bạn đến với Web lừa đảo uy tín')
    st.image('py4.12/hinh41.webp')
    st.write('Chúng tôi chuyên sử dụng các sản phẩm công nghệ chất lượng để phục vụ khách hàng ? Luôn cập nhật và đa dạng các lừa đảo và cam kết sự hài lòng của khách hàng với dịch vụ chuyên nghiệp CAMPUCHIA. Hãy đến và khám phá thế giới của chúng tôi 😎🗿')
    st.write(':house: Địa chỉ nhà: in oHIO , PHƯỜNG cAmPUchIA TỈNH lONdoN THÀNH PHỐ phÍA tÂY bẮC  ')
    st.write(':phone: Điện thoại liên hệ lừa đảo: 676767676767')

st.title('OHIO🚗')
col1, col2, col3 = st.columns(3)

with col1:
    b1 = st.button('Lừa đảo tình dục')
with col2:
    b2 = st.button('Lừa đảo cho vay nặng lãi')
with col3:
    b3 = st.button('Lừa đảo mua vũ khí hạng nặng')

if b1:
    st.header('Danh sách Lừa đảo tình dục')
    col4, col5, col6 = st.columns(3)
    with col4:
        st.image('py4.12/luadao1.jpg', caption='Lừa đảo tình dục MAX - ID: 7632')
    with col5:
        st.image('py4.12/luadao2.jpg', caption='Lừa đảo tình dục truyền thống - ID: 6767')
    with col6:
        st.image('py4.12/luadao3.jpg', caption='Lừa đảo tình dục công nghệ số - ID: 👁️̵̭͉̪̋̄̇ ​̴̳̫̝̰̮̉I​̘̦̯̅̔̓̄ ​̷̯̬̣̌̏͡S​̸͉̹̿͢͝͠E​͍̟̗͍̔̎̅E​̠̏.͂̆̿̋ ​̸̵̳̬̾̽͞Y​̬̌́̉̐͝͡O​̢̢̣͎̾̊͢U​̳̗̘͎͍̽͡ ')

if b2:
    st.header('Danh sách Lừa đảo cho vay nặng lãi')
    col4, col5, col6 = st.columns(3)
    with col4:
        st.image('py4.12/campuchia1.jpg', caption='FREE TIỀN = một vé miễn phí vào lòng đất CAMPUCHIA')
    with col5:
        st.image('py4.12/batcoc1.jpg', caption=' FREE Tiền + làm việc = 👍 ')
    with col6:
        st.image('py4.12/BATCOC.jpg', caption='FREE tiền 100% ko có mối đe dọa nào :))?')

if b3:
    st.header('Danh sách Lừa đảo mua vũ khí hạng nặng')
    col4, col5, col6 = st.columns(3)
    with col4:
        st.image('py4.12/Vukhi1.png', caption='Súng Ak 67')
    with col5:
        st.image('py4.12/Vukhi2.png', caption='Nuke')
    with col6:
        st.image('py4.12/Vukhi2.jpg', caption='Rock?')

st.header('Đặt hàng')
with st.form('Đơn đặt hàng'):
    categories = ('LỪA ĐẢO 1', 'LỪA ĐẢO 2', 'LỪA ĐẢO 3')
    option_category = st.selectbox('Danh mục sản phẩm', categories)
    codes = ('?', '??', '???')
    option_code = st.selectbox('Mã số sản phẩm', codes)
    nums = st.slider('Số lượng bạn muốn đặt:', 0, 10000000, 0)
    name = st.text_input('Họ và tên')
    phone = st.text_input('Số điện thoại nhà riêng >:)')
    address = st.text_input('Địa chỉ Campuchia')
    bill = {
        'Loại sản phẩm': option_category,
        'Mã số': option_code,
        'Số lượng': nums,
        'Họ tên khách hàng': name,
        'Số điện thoại ...': phone,
        'Địa chỉ chuẩn bị bắt cóc :)': address
    }

    submitted = st.form_submit_button("ARE YOU SURE?")
    if submitted:
        st.header('hết cứu: ')
        for x, y in bill.items():
            st.write(x, y)

print_bill = st.checkbox('In giấy tiền')
if print_bill:
    ans = ''
    for x in bill:
        ans += str(x) + ' ' + str(bill[x]) + '\n'
    st.download_button('oh no :)', ans)
st.write('Việc nhẹ lương cao :O , thuê nhân viên thì đăng ký tại đây!!')
oh = st.button('Đăng ký :D')
if oh:
    st.balloons()
    st.title('CHÚC MỪNG :V')

    st.write('Đây là video của người lâu đời muốn truyền lại cho bạn :)')
    st.video("https://youtu.be/QoKyrL54Eeo")

