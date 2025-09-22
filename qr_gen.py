# importing the qrcode library
import qrcode

def build_upi_link(pa, pn, am=None, tn=None, cu='INR'):
    if not pa or not pn:
        raise ValueError("pa and pn are required")
    params = []
    params.append(f"pa={pa}")
    params.append(f"pn={pn}")
    if am:
        params.append(f"am={am}")
    if tn:
        params.append(f"tn={tn}")
    params.append(f"cu={cu}")       
    #genetating custom url from the user input         
    return "upi://pay?" + "&".join(params)   #upi://pay?pa=<payee_vpa>&pn=<payee_name>&am=<amount>&tn=<txn_note>&cu=INR
    
if __name__ == "__main__":
    # Example usage
    pa = input("Enter Payee VPA (pa): ").strip()
    pn = input("Enter Payee Name (pn): ").strip()
    am = input("Enter Amount (optional): ").strip() or None
    tn = input("Enter Transaction Note (optional): ").strip() or None

    upi_link = build_upi_link(pa, pn, am, tn)
    print("Generated UPI link:", upi_link)
    qr_code=qrcode.make(upi_link)
    qr_code.save("qr_code.png")
    qr_code.show()
