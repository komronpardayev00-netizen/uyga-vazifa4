while True:
    try: 
        a =input("tel raqam kirting  ")
        if a.isdigit() and len(a) == 9 :
            print("tug'ri raqam ")
            break
        
        else:
            print("TULIQ kirting ")
            
    except ValueError:
        print("faqat son kirting ")

    