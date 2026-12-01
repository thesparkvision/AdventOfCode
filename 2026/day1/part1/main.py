def find_most_common_ids(ids, how_many=1):
    counter = {}
    for id in ids:
        counter[id] = counter.get(id, 0) + 1
    sorted_counter = list(sorted(counter.items(), key =lambda x: x[1], reverse=True))
    return list(map(lambda x:x[0], sorted_counter))[:how_many]

def find_product(common_ids):
    product = 1
    for id in common_ids:
        product *= id
    return product

def read_ids():
    ids = []
    with open("../input.txt", "r") as file:
        ids = [int(line.strip()) for line in file]
    return ids

def main():
    ids = read_ids()
    common_ids = find_most_common_ids(ids, 3)
    product = find_product(common_ids)
    print(product)

main()
