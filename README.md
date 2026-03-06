# Blockchain Based Biometric Identification System

## 📌 Project Overview
The **Blockchain Based Biometric Identification System** is a secure authentication platform that integrates **biometric recognition (face recognition)** with **blockchain technology** to provide tamper-proof identity verification.

Traditional biometric systems store sensitive data in centralized databases, making them vulnerable to hacking and data manipulation. This project solves the problem by storing authentication records on a **blockchain network**, ensuring **data integrity, transparency, and security**.

The system captures a user’s facial biometric data, processes it using a face recognition algorithm, and verifies the identity through a blockchain-based smart contract.

---

## 🚀 Features

- 🔐 Secure biometric authentication using **face recognition**
- ⛓️ Immutable identity records stored on **blockchain**
- 👤 User registration and authentication
- 📷 Real-time face capture using webcam
- 📜 Smart contracts for identity validation
- 🛡️ Tamper-proof authentication logs

---

## 🏗️ System Architecture

1. **User Registration**
   - Capture biometric data (face image)
   - Extract facial features
   - Store hashed data on blockchain

2. **Authentication**
   - Capture live facial image
   - Compare with stored biometric template
   - Verify identity through blockchain smart contract

3. **Blockchain Storage**
   - Smart contracts manage authentication data
   - Ensures data immutability and security

---

## 🛠️ Technologies Used

### Programming Languages
- Python
- Solidity
- JavaScript

### Frameworks & Libraries
- OpenCV
- Face Recognition Library
- Web3.py

### Blockchain
- Ethereum
- Truffle
- Ganache

### Other Tools
- Node.js
- Flask (for backend)
- Smart Contracts

---

## 📂 Project Structure


BLOCKCHAIN-BASED-BIOMETRIC-IDENTIFICATION-SYSTEM
│
├── app.py # Main application
├── face_recognition.py # Face recognition module
│
├── contracts/ # Smart contracts
│ ├── BiometricAuthV1.sol
│ └── BiometricAuthentication.sol
│
├── migrations/ # Truffle migration scripts
│
├── build/contracts/ # Compiled smart contracts
│
├── blockchain_deploy/ # Blockchain deployment files
│
└── node_modules/ # Node dependencies


---

## ⚙️ Installation

### 1️⃣ Clone the Repository

```bash
git clone https://github.com/yourusername/blockchain-biometric-authentication.git
cd blockchain-biometric-authentication
2️⃣ Install Python Dependencies
pip install opencv-python
pip install face-recognition
pip install flask
pip install web3
3️⃣ Install Node Dependencies
npm install
4️⃣ Start Ganache Blockchain

Run Ganache locally to simulate Ethereum blockchain.

5️⃣ Deploy Smart Contracts
truffle migrate
6️⃣ Run the Application
python app.py
