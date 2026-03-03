from utils import utils
from scipy.spatial import distance

if __name__ == "__main__":
    file = open("in.txt")
    v1 = utils.strToArr(file.readline())
    v2 = utils.strToArr(file.readline())
    print(v1, v2)

    print("manhatten din utils.py: ", utils.manhatten(v1, v2))
    print("manhatten cu functia cityblock(): ", distance.cityblock(v1, v2))
    file.close()