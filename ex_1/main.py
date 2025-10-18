
def total_salary(path):

    salary_data = []
    try:
        with open(path, 'r') as file:
            for line in file:
                salary_data.append(int(line.split(',')[1]))
        
        total_salary = sum(salary_data)
        everage_salary = sum(salary_data) // len(salary_data)

        return total_salary, everage_salary

    except FileNotFoundError:
        print("Error: File not found...")
        exit(1)
    except (IOError, OSError):
        print("Error: File corrupted...")
        exit(1)



total, average = total_salary("./salary_file.txt")
print(f"Загальна сума заробітної плати: {total}, Середня заробітна плата: {average}")