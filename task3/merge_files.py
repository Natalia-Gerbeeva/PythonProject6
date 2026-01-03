import os


def read_files(file_names):
    files_data = []
    base_dir = os.path.dirname(__file__)
    for name in file_names:
        path = os.path.join(base_dir, name)
        with open(path, encoding='utf-8') as file:
            lines = file.readlines()
            files_data.append((name, len(lines), lines))
    return files_data


def write_result(files_data):
    base_dir = os.path.dirname(__file__)
    result_path = os.path.join(base_dir, 'result.txt')
    with open(result_path, 'w', encoding='utf-8') as file:
        for name, count, lines in files_data:
            file.write(name + '\n')
            file.write(str(count) + '\n')
            file.writelines(lines)


if __name__ == '__main__':
    file_names = ['1.txt', '2.txt', '3.txt']
    files_data = read_files(file_names)
    files_data.sort(key=lambda item: item[1])
    write_result(files_data)