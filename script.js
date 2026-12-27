let accounts = {};
const balanceDisplay = document.querySelector(".balance-number");
const transactionDisplay = document.querySelector(".transaction-status ")
const depositButton = document.querySelector(".deposit-btn");
const withdrawButton = document.querySelector(".withdraw-btn");
const transferButton = document.querySelector(".transfer-btn");
const accountSelect = document.querySelector("#account-select");

let currentAccount;

function updateBalance() {
    balanceDisplay.textContent = "$" + accounts[currentAccount].toFixed(2);
}

async function loadAccounts() {
    const response = await fetch("/accounts");
    accounts = await response.json();

    accountSelect.replaceChildren();
    for (const name of Object.keys(accounts)) {
        accountSelect.add(new Option(name, name));
    }
    currentAccount = accountSelect.value;
    if (currentAccount) {
        updateBalance();
    } else {
        transactionDisplay.textContent = "Create an account in main.py first.";
    }
}

accountSelect.addEventListener("change", function() {
    currentAccount = accountSelect.value;
    updateBalance();
    transactionDisplay.textContent = "Successfully swapped accounts";
});

async function sendTransaction(action, amount, recipient) {
    try {
        const response = await fetch("/transaction", {
            method: "POST",
            headers: {"Content-Type": "application/json"},
            body: JSON.stringify({action, account: currentAccount, amount, recipient})
        });
        const data = await response.json();
        if (!response.ok) {
            transactionDisplay.textContent = data.error;
            transactionDisplay.style.color = "#c80b0b";
            return;
        }
        accounts = data;
        updateBalance();
        transactionDisplay.textContent = "Transaction Successful";
        transactionDisplay.style.color = "#24e207";
    } catch {
        transactionDisplay.textContent = "Refresh to check your balance before trying again.";
    }
}

depositButton.addEventListener("click", function() {
    const amount = prompt("Enter deposit amount:");
    if (amount !== null) sendTransaction("deposit", Number(amount));
});

withdrawButton.addEventListener("click", function() {
    const amount = prompt("Enter withdraw amount:");
    if (amount !== null) sendTransaction("withdraw", Number(amount));
});

transferButton.addEventListener("click", function() {
    const recipient = prompt("Enter recipient name:");
    if (recipient === null) return;
    const amount = prompt("Enter transfer amount:");
    if (amount !== null) sendTransaction("transfer", Number(amount), recipient);
});

loadAccounts().catch(function() {
    transactionDisplay.textContent = "Could not load accounts. Check that Flask is running.";
});
