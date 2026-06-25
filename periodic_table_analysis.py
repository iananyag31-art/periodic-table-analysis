import pandas as pd
import matplotlib.pyplot as plt
pd.set_option('display.max_columns', None)
pd.set_option('display.max_rows', None)
df = pd.read_csv("/Users/ananya/Desktop/elementsfinalcsv.csv")

while True:
    print("\n🧪🧪🧪🧪🧪🧪🧪🧪🧪🧪🧪🧪🧪🧪")
    print("\n*☁ ANALYSIS OF PERIODIC TABLE ELEMENTS ☁ *")
    print("\n🥼🥼🥼🥼🥼🥼🥼🥼🥼🥼🥼🥼🥼🥼")
    print("\t\U0001F4BB SELECT AN OPTION \U0001F4BB\n")
    print("1. STATISTICS OF THE DATASET ")
    print("2. NUMBER OF ELEMENTS BY THEIR MAGNETIC TYPE")
    print("3. TOP 5 AND BOTTOM 5 ELEMENTS BY DENSITY (FIRST 80 ELEMENTS)")
    print("4. RADIOACTIVE ELEMENTS ")
    print("5. ELEMENTS OF P BLOCK " )
    print("6. ELEMENTS HAVING NEGATIVE ELECTRONEGATIVITY")
    print("7. NEIGHBOURS OF THE ELEMENT")
    print("8. DISPLAY USES OF AN ELEMENT BY ATOMIC NUMBER")
    print("9. DISPLAY DESCRIPTION OF AN ELEMENT BY ATOMIC NUMBER ")
    print("10. DISCOVERY DETAILS OF ELEMENT ")
    print("11. KNOW ABOUT THE SERIES")
    print("12. LINE CHART OF THERMAL CONDUCTIVITY VS ATOMIC NUMBER")
    print("13. HISTOGRAM REPRESENTING DISTRIBUTION OF ELEMENTS BY ATOMIC MASS ")
    print("14. LINE CHART OF ATOMIC RADIUS V/S ATOMIC NO(1-30) ")
    print("15. LINE CHART PLOTTING TREND OF MELTING AND BOLING POINTS OF FIRST 90 ELEMENTS ") 
    print("16. BARCHART SHOWING NUMBER OF ELEMENTS VS NUMBER OF ISOTOPES ")
    print("17. EXIT (PRESS ANY KEY TO QUIT)")
    print("\n🧪🧪🧪🧪🧪🧪🧪🧪🧪🧪🧪🧪🧪🧪")
    ch=input("Enter your choice \U00012328 ")
    if ch=='1':
        print("~~~STATISTICS OF THE DATASET~~~")
        print("Number of rows:",df.shape[0])
        print("Number of columns:",df.shape[1])
        print("~~~~~~~~~~~~~")
    elif ch=='2':
        magnetic_count = df.groupby("Magnetic_Type")["Magnetic_Type"].count()
        print("Number of Elements by Magnetic Type:\n")
        print(magnetic_count)

            
    elif ch=='3':
        df_80 = df.head(80)
        df_sorted = df_80.sort_values(by="density", ascending=True)
        min_values = df_sorted.head(5)  
        max_values = df_sorted.tail(5)   
        print("\nTop 5 Densest Elements (Among First 80) \n")
        print(max_values[["name", "density", "period"]])

        print("\nBottom 5 Least Dense Elements (Among First 80) \n")
        print(min_values[["name", "density", "period"]])
                
    elif ch=='4':
         
        radioact=df[df['is_radioactive']=='radioactive']
        print("\nRADIOACTIVE ELEMENTS\n")
        print(radioact[['atomic_number', 'name', 'is_radioactive','HalfLife','Lifetime','Decay_Mode']].to_string(index=False))

    elif ch=='5':
        p_block=df[df['block']=='p']
        print("\nELEMENTS OF P BLOCK \n")
        print(p_block[['atomic_number', 'name', 'symbol','series','Phase','Color']].to_string(index=False))

    elif ch=='6':
        nEN=df[df['electron_affinity']<0]
        print("\nELEMENTS HAVING NEGATIVE ELECTRON NEGATIVITY \n")
        print(nEN[['atomic_number', 'name', 'electron_affinity']].to_string(index=False))

    elif ch=='7':
        atomicno = int(input("Enter the atomic number of the element: "))
        current = df[df["atomic_number"] == atomicno]
        previous = df[df["atomic_number"] == atomicno - 1]
        next_el = df[df["atomic_number"] == atomicno + 1]
        print("\nElement you entered:")
        print(current[["name", "symbol", "atomic_number","block"]].to_string(index=False))
        print("\nPrevious Element:")
        print(previous[["name", "symbol", "atomic_number","block"]].to_string(index=False))
        print("\n Next Element:")
        print(next_el[["name", "symbol", "atomic_number","block"]].to_string(index=False))
    elif ch=='8':
        atomicno = int(input("Enter the atomic number of the element: "))
        element = df[df["atomic_number"] == atomicno]
        if not element.empty:
            print("\n Element Details:")
            print(element[["name", "uses"]])
        else:
            print("\n Element not found. Please check the atomic number and try again.")
            
    elif ch=='9':
        atomicno = int(input("Enter the atomic number of the element: "))
        element = df[df["atomic_number"] == atomicno]
        print("\n Element Description \n")
        print(element[['atomic_number',"name", "symbol",'block','period','series','electron_configuration','Phase',
                       'description']].transpose())

    elif ch=='10':
        atmno=int(input("Enter the atomic no to know the element's disovery details:"))
        element=df[df['atomic_number']==atmno]
        print("\n DISCOVERY DETAILS OF ELEMENT \n")
        print(element[['atomic_number','name','discoverers','discovery_location','discovery_year','name_origin']].transpose().to_string(header=False))
    elif ch=='11':
       srl=input("Enter the series name to know the details of its elements:")
       sname=df[df['series']==srl]
       print("elements of",srl,"series")
       print(sname[['atomic_number','name','symbol','group_id','period','series']].to_string(index=False))

    elif ch=='12':
        plt.plot(df["atomic_number"], df["Thermal_Conductivity"], marker='*',markersize=5,linestyle='--',linewidth=2)
        plt.title("Thermal Conductivity vs Atomic Number")
        plt.xlabel("Atomic Number")
        plt.ylabel("Thermal Conductivity ")
        plt.show()
    elif ch=='13':
        plt.hist(df["mass"],color="skyblue",edgecolor='magenta')
        plt.title("Distribution of Elements by Atomic Mass")
        plt.xlabel("Atomic Mass")
        plt.ylabel("Number of Elements")
        plt.show()
    elif ch=='14':
        df = df.head(30)
        plt.plot(df["atomic_number"], df["atomic_radius"], marker='o', markersize=6, linestyle='-', linewidth=2, color='green')
        plt.title("Atomic Radius vs Atomic Number (First 30 Elements)")
        plt.xlabel("Atomic Number")
        plt.ylabel("Atomic Radius")
        plt.show()
    elif ch=='15':
        df=df.head(90)
        plt.plot(df["atomic_number"],df["boiling_point"],marker="*",linestyle="--",color="magenta",label="Boiling Point")
        plt.plot(df["atomic_number"],df["melting_point"],marker="*",linestyle="--",color="blue",label="Melting Point")
        plt.title("Trend of melting and boling points of first 90 elements")
        plt.xlabel("Atomic number")
        plt.ylabel("Temperature")
        plt.legend(loc='upper left')
        plt.show()
    elif ch=='16':
       isotope_counts = df["isotopes"].value_counts()
       plt.bar(isotope_counts.index, isotope_counts.values, color="blue")
       plt.title("Number of Elements vs Number of Isotopes")
       plt.xlabel("Number of Isotopes")
       plt.ylabel("Number of Elements")
       plt.show()
    else:
        
        print('\U0001f64f Thank you \U0001f64f')
        break
    input('Press any key to continue...')
    
    
    
    
