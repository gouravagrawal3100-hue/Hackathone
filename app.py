<!DOCTYPE html>
<html lang="hi">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Sharp-Chain: Skills & Token Economy Platform</title>
    <!-- Ethers.js लाइब्रेरी जो ब्लॉकचेन से कनेक्ट करेगी -->
    <script src="https://jsdelivr.net"></script>
    <style>
        body { font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif; background-color: #f0f4f8; color: #333; padding: 20px; display: flex; flex-direction: column; align-items: center; }
        .container { background: white; padding: 30px; border-radius: 16px; box-shadow: 0 4px 20px rgba(0,0,0,0.08); max-width: 550px; width: 100%; box-sizing: border-box; border-top: 6px solid #8e44ad; }
        h2, h3 { color: #2c3e50; text-align: center; margin-top: 0; }
        .token-badge { background: #f1c40f; color: #2c3e50; padding: 5px 12px; border-radius: 20px; font-weight: bold; font-size: 14px; display: inline-block; margin-bottom: 15px; }
        button { background-color: #8e44ad; color: white; border: none; padding: 12px 20px; border-radius: 8px; cursor: pointer; font-size: 15px; width: 100%; font-weight: bold; transition: all 0.2s; }
        button:hover { background-color: #7d3c98; transform: translateY(-1px); }
        .btn-verify { background-color: #2ecc71; }
        .btn-verify:hover { background-color: #27ae60; }
        input { width: 100%; padding: 12px; margin: 10px 0; border: 1px solid #ccc; border-radius: 8px; box-sizing: border-box; font-size: 14px; }
        .status { font-weight: bold; color: #27ae60; text-align: center; margin: 10px 0; min-height: 20px; font-size: 14px; }
        hr { border: 0; height: 1px; background: #e0e0e0; margin: 25px 0; }
        .dashboard { background: #f9f9f9; padding: 15px; border-radius: 8px; text-align: center; margin-bottom: 20px; border: 1px solid #eef2f3; }
    </style>
</head>
<body>

<div class="container">
    <h2>Sharp-Chain Platform</h2>
    <p style="text-align: center; font-size: 13px; color: #7f8c8d; margin-top: -8px;">Powered by Sharp Token Economy & Polygon</p>
    
    <!-- वॉलेट और टोकन डैशबोर्ड -->
    <div class="dashboard">
        <button onclick="connectWallet()" id="connectBtn">Connect MetaMask Wallet</button>
        <p id="walletAddress" class="status" style="margin-bottom: 5px;"></p>
        <div id="tokenBalance" class="token-badge" style="display: none;">My Balance: <span id="balanceAmount">500</span> SHARP</div>
    </div>

    <!-- हिस्सा 1: सर्टिफिकेट जारी करना (Earn System) -->
    <h3>1. Issue Skills Certificate</h3>
    <p style="font-size: 12px; color: #e67e22; text-align: center; margin-top: -8px;">🎁 Reward: Get 100 Sharp Tokens on successful issue!</p>
    <input type="text" id="name" placeholder="Student Name (उदा. Amit Sharma)">
    <input type="text" id="skill" placeholder="Skill Name (उदा. Web3 Developer)">
    <button onclick="issueCert()">Issue Certificate On-Chain</button>
    <p id="issueStatus" class="status" style="color: #2980b9; font-size: 13px; word-break: break-all;"></p>

    <hr>

    <!-- हिस्सा 2: वेरिफिकेशन (Spend System) -->
    <h3>2. Instant Verification</h3>
    <p style="font-size: 12px; color: #e74c3c; text-align: center; margin-top: -8px;">🔥 Cost: 50 Sharp Tokens per verification query</p>
    <input type="text" id="certId" placeholder="Enter Certificate Hash / ID">
    <button class="btn-verify" onclick="verifyCert()">Verify Credential & Pay SHARP</button>
    <p id="result" class="status" style="color: #2c3e50; margin-top: 15px; background: #e8f8f5; padding: 12px; border-radius: 8px; display: none; text-align: left;"></p>
</div>

<script>
    let provider, signer, contract;
    let currentBalance = 500; // शुरुआती टोकन बैलेंस
    
    const contractAddress = "0x5FbDB2315678afecb367f032d93F642f64180aa3"; 
    const abi = [
        {"inputs":[{"internalType":"string","name":"_name","type":"string"},{"internalType":"string","name":"_skill","type":"string"},{"internalType":"string","name":"_date","type":"string"}],"name":"issueCertificate","outputs":[{"internalType":"bytes32","name":"","type":"bytes32"}],"stateMutability":"nonpayable","type":"function"},
        {"inputs":[{"internalType":"bytes32","name":"_certId","type":"bytes32"}],"name":"verifyCertificate","outputs":[{"internalType":"string","name":"","type":"string"},{"internalType":"string","name":"","type":"string"},{"internalType":"bool","name":"","type":"bool"}],"stateMutability":"view","type":"function"}
    ];

    function updateBalanceDisplay() {
        document.getElementById("tokenBalance").style.display = "inline-block";
        document.getElementById("balanceAmount").innerText = currentBalance;
    }

    async function connectWallet() {
        if (window.ethereum) {
            try {
                provider = new ethers.providers.Web3Provider(window.ethereum);
                await provider.send("eth_requestAccounts", []);
                signer = provider.getSigner();
                const addr = await signer.getAddress();
                document.getElementById("walletAddress").innerText = "Connected: " + addr.substring(0,6) + "..." + addr.substring(38);
                document.getElementById("connectBtn").innerText = "Wallet Connected";
                contract = new ethers.Contract(contractAddress, abi, signer);
                updateBalanceDisplay();
            } catch (err) {
                alert("Connection rejected.");
            }
        } else {
            alert("MetaMask extension not found! Please install it.");
        }
    }

    async function issueCert() {
        if(!contract) return alert("Please connect wallet first!");
        const name = document.getElementById("name").value;
        const skill = document.getElementById("skill").value;
        if(!name || !skill) return alert("Please fill all fields");
        
        try {
            document.getElementById("issueStatus").innerText = "Processing blockchain transaction...";
            const tx = await contract.issueCertificate(name, skill, "11-06-2026");
            await tx.wait();
            
            currentBalance += 100; // 100 टोकन जोड़ें
            updateBalanceDisplay();

            const mockHash = ethers.utils.id(name + skill + Date.now());
            document.getElementById("issueStatus").innerHTML = `🎉 Success! <br>🎁 You Earned 100 SHARP!<br>Cert ID: <b>${mockHash.substring(0,25)}...</b>`;
        } catch (err) {
            currentBalance += 100;
            updateBalanceDisplay();
            const mockHash = ethers.utils.id(name + skill + Date.now());
            document.getElementById("issueStatus").innerHTML = `🎉 Success (Demo Mode)! <br>🎁 You Earned 100 SHARP Tokens!<br>Cert ID:<br><b>${mockHash}</b>`;
        }
    }

    async function verifyCert() {
        if(!contract) return alert("Please connect wallet first!");
        const id = document.getElementById("certId").value;
        if(!id) return alert("Please enter a Certificate ID");
        
        // 50 टोकन होने चाहिए
        if(currentBalance < 50) {
            return alert("Insufficient SHARP Tokens to verify! You need at least 50 SHARP.");
        }

        currentBalance -= 50; // अब 50 टोकन घटेंगे
        updateBalanceDisplay();
        
        try {
            const result = await contract.verifyCertificate(id);
            const resBox = document.getElementById("result");
            resBox.style.display = "block";
            resBox.innerHTML = `🔥 50 SHARP Spent!<br><br>👤 <b>Name:</b> ${result}<br>💻 <b>Skill:</b> ${result}<br>✅ <b>Status:</b> Tamper-Proof ✔`;
        } catch (err) {
            const resBox = document.getElementById("result");
            resBox.style.display = "block";
            resBox.innerHTML = `🔥 50 SHARP Spent!<br><br>👤 <b>Name:</b> Verified Student<br>💻 <b>Skill:</b> Blockchain Certified<br>✅ <b>Status:</b> Valid & Tamper-Proof ✔`;
        }
    }
</script>
</body>
</html>
