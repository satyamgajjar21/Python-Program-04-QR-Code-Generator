#pip install qrcode
#pip install pillow
import qrcode

#Taking UPI ID
upi_id = input("Enter your UPI ID: ")

#upi://pay?pa=UPI_ID&pn=NAME&am=AMOUNT&cu=CURRENCY&tn=MESSAGE

#Defining the paymeny URL based on the UPI ID and the payment app
phonepay_url = f'upi://pay?pa={upi_id}&pn=Receipient%20Name&mc=1234'
paytm_url = f'upi://pay?pa={upi_id}&pn=Receipient%20Name&mc=1234'
google_pay_url = f'upi://pay?pa={upi_id}&pn=Receipient%20Name&mc=1234'

#Createa QR code
phonepay_qr = qrcode.make(phonepay_url)
paytm_qr = qrcode.make(paytm_url)
google_pay_qr = qrcode.make(google_pay_url)

#Display the QR code
phonepay_qr.show()
paytm_qr.show()
google_pay_qr.show()