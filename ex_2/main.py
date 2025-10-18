def get_cats_info(path):
    cats_data = []
   
    try:
        with open(path, 'r') as file:
            for line in file:
                data = line.split(',')
                cats_data.append({"id": data[0],"name": data[1], "age": int(data[2])})

        return cats_data
    except FileNotFoundError:
        print("Error: File not found...")
        exit(1)
    except (IOError, OSError):
        print("Error: File corrupted...")
        exit(1)



cats_info = get_cats_info("./cats_file.txt")
print(cats_info)