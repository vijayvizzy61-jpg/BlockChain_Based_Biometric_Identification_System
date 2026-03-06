from deepface import DeepFace
import cv2
import os
import hashlib
import json
from web3 import Web3

# Connect to the Ethereum blockchain (via Ganache or any network)
web3 = Web3(Web3.HTTPProvider('http://localhost:7545'))  # Ganache default URL
contract_address = 'YOUR_CONTRACT_ADDRESS'  # Replace with the actual contract address
contract_abi = 'YOUR_CONTRACT_ABI'  # Replace with your deployed contract ABI
contract = web3.eth.contract(address=contract_address, abi=contract_abi)

# Function to generate a hash of the face embedding
def get_face_encoding_hash(image_path):
    embedding = DeepFace.represent(img_path=image_path, model_name="Facenet")[0]["embedding"]
    embedding_str = str(embedding)
    hash_obj = hashlib.sha256(embedding_str.encode())
    return hash_obj.hexdigest()

# Function to register a new user with multiple images and metadata
def register_user(user_id, image_paths, name, bio, account_address, private_key):
    user_dir = os.path.join("known_faces", user_id)
    if not os.path.exists(user_dir):
        os.makedirs(user_dir)

    # Save multiple images
    for i, image_path in enumerate(image_paths):
        img = cv2.imread(image_path)
        if img is None:
            raise ValueError(f"Could not read image at {image_path}")
        cv2.imwrite(os.path.join(user_dir, f"image_{i}.jpg"), img)

    # Save metadata (name and bio)
    metadata = {"name": name, "bio": bio}
    with open(os.path.join("metadata", f"{user_id}.json"), "w") as f:
        json.dump(metadata, f)

    print(f"User {user_id} registered successfully with {len(image_paths)} images!")

    # Generate the face hash from one of the images (or all)
    face_hash = get_face_encoding_hash(image_paths[0])  # You can use the first image for the hash

    # Interact with the blockchain to register the user
    transaction = contract.functions.register(face_hash).buildTransaction({
        'chainId': 1337,  # Adjust this based on your network
        'gas': 2000000,
        'gasPrice': web3.toWei('20', 'gwei'),
        'nonce': web3.eth.getTransactionCount(account_address),
    })

    signed_transaction = web3.eth.account.signTransaction(transaction, private_key)
    tx_hash = web3.eth.sendRawTransaction(signed_transaction.rawTransaction)

    print(f"Transaction hash for user registration: {web3.toHex(tx_hash)}")

# Function to authenticate a user
def authenticate_user(image_path, contract):
    known_faces_dir = "known_faces"
    test_hash = get_face_encoding_hash(image_path)

    # Check if the test_hash exists in the blockchain for any user
    user_authenticated = False
    for user_id in os.listdir(known_faces_dir):
        user_dir = os.path.join(known_faces_dir, user_id)
        if not os.path.isdir(user_dir):
            continue

        # Compare with all images of the user
        for image_file in os.listdir(user_dir):
            known_image_path = os.path.join(user_dir, image_file)
            try:
                result = DeepFace.verify(img1_path=image_path, img2_path=known_image_path, model_name="Facenet")
                if result["verified"]:
                    # Now, check if the face hash is in the blockchain
                    stored_face_hash = contract.functions.userFaceHash(user_id).call()

                    if stored_face_hash == test_hash:
                        # Load metadata from the file system
                        with open(os.path.join("metadata", f"{user_id}.json"), "r") as f:
                            metadata = json.load(f)
                        print(f"User {user_id} authenticated successfully!")
                        user_authenticated = True
                        return user_id, test_hash, metadata["name"], metadata["bio"]
            except Exception as e:
                print(f"Error comparing with {known_image_path}: {e}")

    if not user_authenticated:
        print("Authentication failed: User not found.")
    return None, None, None, None
