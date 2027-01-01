const params = new URLSearchParams(location.search);
const url = params.get("url");
const blocked = params.get("verdict") === "Malicious";

const title = document.getElementById("title");
title.textContent = blocked ? "🚫 Fraud link blocked" : "⚠️ Suspicious link";
title.style.color = blocked ? "red" : "orange";
document.getElementById("url").textContent = url;

document.getElementById("back").onclick = () =>
  chrome.tabs.update({ url: "chrome://newtab" });

const go = document.getElementById("go");
go.hidden = blocked;
go.onclick = async () => {
  const { allowed = [] } = await chrome.storage.session.get("allowed");
  await chrome.storage.session.set({ allowed: [...allowed, url] });
  location.href = url;
};