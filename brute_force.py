import hashlib
import sys 
import os 
try:  
    
    password_hash = input("enter the hash of the password: ")
    print("avalaible algorithms, please type in the name\n " \
    "SHA256\n" \
    "SHA512\n" \
    "MD5\n" \
    "SHA224\n" \
    "SHA224\n" \
    "SHA384\n")
    algorithm = input("what algorithm was used: ").lower()
    while len(algorithm) == 0:
        algorithm = input("what algorithm was used: ").lower()
    
    files = r"C:\Users\sven-\Desktop\coding_projects\brute force\rockyou.txt"
    
    with open(files, "r") as file:
        for line in file:
            line = line.strip()

            if algorithm == "sha256" or algorithm == "sha-256":
                test_hash = hashlib.sha256(line.encode("utf-8")).hexdigest()
            elif algorithm == "sha512" or algorithm == "sha-512":
                test_hash = hashlib.sha512(line.encode("utf-8")).hexdigest()
            elif algorithm == "md5" or algorithm == "md-5":
                test_hash = hashlib.md5(line.encode("utf-8")).hexdigest()
            elif algorithm == "sha224" or algorithm == "sha-224":
                test_hash = hashlib.sha224(line.encode("utf-8")).hexdigest()
            elif algorithm == "sha384" or algorithm == "sha-384":
                test_hash = hashlib.sha384(line.encode("utf-8")).hexdigest()

            if test_hash == password_hash:
                print("correct password found: " + line )  
                sys.exit()
            else:
                print("not yet found: "+ test_hash)
except KeyboardInterrupt:
    os.system('cls||clear')
    print("\n")
    print("Bye ! :)") 
     
    
    
