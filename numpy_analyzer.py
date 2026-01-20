import numpy as np

class DataAnalytics:
    def __init__(self):
        self.arr1 = None
        self.arr2 = None
        self.arr3 = None
    
    # create 1-D array
    def create_arr1(self):
        n = int(input("Enter number of elements : "))
        e1 = []
        for i in range(n):
            e1.append(float(input()))
        self.arr1 = np.array(e1)

        print(self.arr1)

    # create 2-D array
    def create_arr2(self):
        r = int(input("Enter number of rows : "))
        c = int(input("Enter number of Columns : "))
        data = []
        for i in range(r):
            row = []
            for j in range(c):
                row.append(float(input()))
            data.append(row)
        self.arr2 = np.array(data)
        print(self.arr2)

    # create 3-D array
    def create_arr3(self):
        d = int(input("Enter depth : "))
        r = int(input("Enter number of rows: "))
        c = int(input("Enter number of Columns : "))
        
        data = []
        for i in range(d):
            row = []
            for j in range(r):
                col = []
                for k in range(c):
                    col.append(float(input()))
                row.append(col)
            data.append(row)
        self.arr3 = np.array(data)
        print(self.arr3)

    # indexing and slicing operation
    def index_slicing(self):
        while True:
            print("\n============Indexing and Slicing Operation========")
            print("1. 1-D Array")
            print("2. 2-D Array")
            print("3. 3-D Array")
            print("4. Exit")
            print()

            ch = int(input("Enter Your choice "))

            if ch == 1:
                while True:
                    print("\n===============Indexing and Slicing 1-D Array==========")
                    print("Original Array : \n",self.arr1)
                    print("\n1.Indexing")
                    print("2.Slicing")
                    print("3.Go main menu")
                    print()

                    ch1 = int(input("Enter your choice : "))
                    if ch1 == 1:
                        n = int(input("Enter index number :"))
                        print("Element : ",self.arr1[n])
                    elif ch1 == 2:
                        s = int(input("Enter Start index : "))
                        e = int(input("Enter end index :"))
                        sp = int(input("Enter step(enter default 1) : "))
                        print("Slice : \n",self.arr1[s:e:sp])
                    elif ch1 == 3:
                        break
                    else:
                        print("Invalid choice")

            elif ch == 2:
                while True:
                    print("\n===============Indexing and Slicing 2-D Array==========")
                    print("Original Array : \n",self.arr2)

                    print("\n1.Indexing")
                    print("2.Slicing")
                    print("3.Go main menu")
                    print()

                    ch1 = int(input("Enter your choice : "))
                    if ch1 == 1:
                        r = int(input("Enter row index :"))
                        c = int(input("Enter columns index :"))
                        print("Element : ",self.arr2[r,c])
                    elif ch1 == 2:
                        r1 = int(input("Enter row Start index : "))
                        r2 = int(input("Enter row end index :"))
                        sp = int(input("Enter row step(default enter 1) : "))
                        c1 = int(input("Enter columns Start index : "))
                        c2 = int(input("Enter columns end index :"))
                        sp1 = int(input("Enter columns step(default enter 1) : "))

                        print("Slice : \n",self.arr2[r1:r2:sp,c1:c2:sp1])
                    elif ch1 == 3:
                        break
                    else:
                        print("Invalid choice")
            elif ch == 3:
                while True:
                    print("\n===============Indexing and Slicing 3-D Array==========")
                    print("Original Array : \n",self.arr3)
                    print("\n1.Indexing")
                    print("2.Slicing")
                    print("3.Go main menu")
                    print()

                    ch1 = int(input("Enter your choice : "))
                    if ch1 == 1:
                        d = int(input("Enter level : "))
                        r = int(input("Enter row index :"))
                        c = int(input("Enter columns index :"))
                        print("Element : ",self.arr2[d,r,c])
                    elif ch1 == 2:
                        d1 = int(input("Enter level Start index : "))
                        d2= int(input("Enter level end index :"))
                        sp1 = int(input("Enter level step(default enter 1) : "))
                        r1 = int(input("Enter row Start index : "))
                        r2 = int(input("Enter row end index :"))
                        sp2 = int(input("Enter row step(default enter 1) : "))
                        c1 = int(input("Enter columns Start index : "))
                        c2 = int(input("Enter columns end index :"))
                        sp3 = int(input("Enter columns step(default enter 1) : "))

                        print("Slice : \n",self.arr2[d1:d2:sp1,r1:r2:sp2,c1:c2:sp3])
                    elif ch1 == 3:
                        break
                    else:
                        print("Invalid choice")

            elif ch == 4:
                break
            else:
                print("Invalid choice")
    
    # mathematical operation
    def math_operation(self):
        print("Create new Array : ")
        r = int(input("Enter number of row : "))
        c = int(input("Enter number of columns :"))
        new_array =np.array([list(map(float,input().split())) for _ in range(r)])

        while True:
            print("\n========Mathematical Operations========")
            print("1. Addition")
            print("2. Subtraction")
            print("3. Multiplication")
            print("4. Division")
            print("5. Dot Product ")
            print("6. Matrix Multiplication")
            print("7.Go main menu")

            ch = int(input("Enter you choice : "))
            print("Original Array : \n",self.arr2)
            print("New Array : \n",new_array)

           

            if ch == 1:
                print("Addition : \n",self.arr2 + new_array)
            elif ch == 2:
                print("Subtraction : \n",self.arr2 - new_array)
            elif ch == 3:
                print("Multiplication : \n",self.arr2 * new_array)
            elif ch == 4:
                print("Division : \n",self.arr2 / new_array)
            elif ch == 5:
                 print("Dot Product : \n",np.dot(self.arr2 , new_array))
            elif ch == 6:
                print("Matrix Multiplication Result:\n",self.arr2 @ new_array)
            elif ch == 7:
                break
            else:
                print("Invalid choice")
    
    # search operation
    def search(self):
        print("Original Array : \n",self.arr2)
        val = float(input("Enter element which you want to search : :"))
        result = np.where(self.arr2 == val)
        print(f" element {val} Found at index {result} ")

    # sort operation
    def sort_array(self):
        while True:
            print("\n=======Sort Array=========")
            print("1.Sort 1-D Array ")
            print("2.Sort 2-D Array")
            print("3.Sort 3-D Array")
            print("4. Go main menu\n")

            ch = int(input("Enter your choice:"))
            if ch == 1:
                print("============Sort 1-D Array=========")
                print("Original Array: \n",self.arr1)
                while True:
                    print("\n1.Ascending")
                    print("2.Descending")
                    print("3.Go back")
                    print()

                    ch1 = int(input("Enter your choice:"))
                    if ch1 == 1:
                        as_sort = np.sort(self.arr1)
                        print(as_sort)
                    elif ch1 == 2:
                        desc = np.sort(self.arr1)[::-1]
                        print(desc)
                    elif ch1 == 3:
                        break
                    else:
                        print("Invalid choice")
            elif ch == 2 :
                print("============Sort 2-D Array=========")
                print("Original Array: \n",self.arr2)

                while True:
                    print("\n1.Ascending")
                    print("2.Descending")
                    print("3.Go back")
                    print()

                    ch2 = int(input("Enter your choice"))
                    if ch2 == 1:
                        ax = int(input("Enter Axis : "))
                        as_sort = np.sort(self.arr2,axis=ax)
                        print(as_sort)
                    elif ch2 == 2:
                        ax1 = int(input("Enter Axis : "))
                        desc = np.sort(self.arr2,axis=ax1)[::-1,::-1]
                        print(desc)
                    elif ch2 == 3:
                        break
                    else:
                        print("Invalid choice")
            elif ch == 3 :
                print("============Sort 3-D Array=========")
                print("Original Array: \n",self.arr3)

                while True:
                    print("\n1.Ascending")
                    print("2.Descending")
                    print("3.Go back")
                    print()
                    ch3 = int(input("Enter your choice"))
                    if ch3 == 1:
                        ax2 = int(input("Enter Axis : "))
                        as_sort = np.sort(self.arr3,axis=ax2)
                        print(as_sort)
                    elif ch3 == 2:
                        ax3 = int(input("Enter Axis : "))
                        desc = np.sort(self.arr3,axis=ax3)[::-1,::-1,::-1]
                        print(desc)
                    elif ch3 == 3:
                        break
                    else:
                        print("Invalid choice")
            elif ch == 4:
                break
            else:
                print("Invalid choice")

    # filter operation
    def filter_array(self):
        print("Original Array: \n",self.arr2)
        n = int(input("Enter number (show elements greater than this):"))
        filter_data = self.arr2[self.arr2 > n]
        print(f"Filter ( arr > {n}) : {filter_data}")
    
    # aggregates operation
    def aggregates(self):
        print("Original Array: \n",self.arr2)

        print("\n===============Aggregates Operation=========")
        print("Original Array :\n",self.arr2)
        print("Sum : ",np.sum(self.arr2))
        print("Mean : ",np.mean(self.arr2))
        print("Median : ",np.median(self.arr2))
        print("Variance : ",np.var(self.arr2))
        print("Standard Deviation : ",np.std(self.arr2))

    # statistics operation
    def statistics_operation(self):
        print("\n================Statistics============")
        print("Original Array: \n",self.arr2)
        n= int(input("Enter percentile : "))
        print(" Min : ",np.min(self.arr2))
        print(" Max : ",np.max(self.arr2))
        per = np.percentile(self.arr2,n)
        print(f"Percentile ({n}%) : {per}")

    @staticmethod
    def correlation():
        r = int(input("Enter number of row :"))
        c = int(input("Enter number of columns : "))

        print("====Enter First Array===")
        arr1 = np.array([list(map(float,input(f"Enter Total {r * c} element : ").split()))]).reshape(r,c)
        print("====Enter Second Array===")
        arr2 = np.array([list(map(float,input(f"Enter Total {r * c} element : ").split()))]).reshape(r,c)

        if np.shape(arr1) != np.shape(arr2):
            print("Please enter arrays of the same shape \n")
            return
        print("First Array : \n",arr1)
        print("\nSecond Array : \n",arr2)
        cor = np.corrcoef(arr1,arr2)
        print("Correlation between two arrays \n",cor)
        
    def combine(self):
        print("Original Array : \n",self.arr2)
        print("create new array")
        r = int(input("Enter number of row :"))
        c = int(input("Enter number of columns : "))
        arr = [list(map(float,input(f"Enter Total {r * c} element : ").split()))]
        new_array = np.array(arr).reshape(r,c)
        print(new_array)
        ax = int(input("Enter axis :"))
        cat = np.concatenate((self.arr2,new_array),axis=ax)
        print(cat)
    def splitting(self):
        print("Original Array : \n",self.arr2)

        n = int(input("Enter split number :"))
        spl = np.array_split(self.arr2,n)
        print(spl)

d = DataAnalytics()
while True:
    print("\n=============Main menu====================")
    print("1.Create Array")
    print("2.Indexing and Slicing")
    print("3.Math Operations (only 2D)")
    print("4.Search / Sort / Filter")
    print("5.Aggregate Operations (only 2D)")
    print("6.Statistics (only 2D)")
    print("7.Correlate")
    print("8.combine")
    print("9.Split")
    print("0.Exit")
    print()

    ch = int(input("Enter your choice :"))

    if ch == 1:
        while True:
            print("\n1. 1-D Array")
            print("2. 2-D Array")
            print("3. 3-D Array")
            print("4.Go main menu")
            print()
            c = int(input("Enter your choice :"))
            if c == 1:
                d.create_arr1()
            elif c == 2:
                d.create_arr2()
            elif c == 3:
                d.create_arr3()
            elif c == 4:
                break
            else:
                print("Invalid choice")
    elif ch == 2:
        d.index_slicing()
    elif ch == 3:
        d.math_operation()
    elif ch == 4:
        while True:
            print("\n================Search / Sort / Filter=============")
            print("1.Search (only 2D)")
            print("2.Sort")
            print("3.filter (only 2D)")
            print("4.Go back")

            ch1 = int(input("Enter your choice:"))

            if ch1 == 1:
                d.search()
            elif ch1 == 2:
                d.sort_array()
            elif ch1 == 3:
                d.filter_array()
            elif ch1 == 4:
                break
            else:
                print("Invalid choice")
    elif ch == 5:
        print("=============Aggregates Operation===========")
        d.aggregates()
    elif ch == 6:
        print("=============Statistics Operation===========")
        d.statistics_operation()
    elif ch == 7:
        print("============Correlation==========")
        d.correlation()
    elif ch == 8:
        print("===============Combine array==========")
        d.combine()
    elif ch == 9:
        print("===============Splitting Array============")
        d.splitting()
    elif ch == 0:
        break
    else:
        print("Invalid Choice")



