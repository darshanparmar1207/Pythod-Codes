def calculate_gst(amount,rate):
    gst_amount = (amount * rate)/18
    total_amount = amount+gst_amount
    return gst_amount,total_amount 
def main():
    amount = float(input("enter the amount  : "))
    rate = float(input("enter the GST rate in persentage :"))
   
    gst_amount,total_amount =calculate_gst(amount,rate)
    print("GST amount:",gst_amount)
    print("total amount(including GST):",total_amount)
if __name__=="__main__":
    main()