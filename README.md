## UPI QR Code Generator Using Python

### Project Overview
This project generates UPI payment QR codes using Python.
It allows users to enter a UPI ID and instantly creates QR codes compatible with popular UPI payment applications.

The QR codes can be scanned using mobile payment apps to initiate a transaction.

### Objective
The objective of this project is to demonstrate how UPI payment links can be converted into QR codes using Python libraries.
It focuses on automation, user input handling, and QR code generation.

### Features
1 Accepts UPI ID as user input  
2 Generates UPI payment URLs dynamically  
3 Creates QR codes for multiple payment platforms  
4 Displays QR codes instantly  
5 Simple and lightweight implementation  

### How the Program Works
1 The user is prompted to enter their UPI ID  
2 A UPI payment URL is generated using the provided UPI ID  
3 Separate URLs are created for different payment applications  
4 QR codes are generated from each payment URL  
5 The generated QR codes are displayed on the screen  

### UPI Payment URL Format
The UPI payment link follows this general structure  
upi://pay?pa=UPI_ID&pn=RecipientName&mc=MerchantCode  

### Code Implementation
```python
import qrcode

upi_id = input("Enter your UPI ID: ")

phonepay_url = f'upi://pay?pa={upi_id}&pn=Receipient%20Name&mc=1234'
paytm_url = f'upi://pay?pa={upi_id}&pn=Receipient%20Name&mc=1234'
google_pay_url = f'upi://pay?pa={upi_id}&pn=Receipient%20Name&mc=1234'

phonepay_qr = qrcode.make(phonepay_url)
paytm_qr = qrcode.make(paytm_url)
google_pay_qr = qrcode.make(google_pay_url)

phonepay_qr.show()
paytm_qr.show()
google_pay_qr.show()
