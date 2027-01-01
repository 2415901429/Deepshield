chrome.webNavigation.onBeforeNavigate.addListener(async ({ tabId, url, frameId }) => {
  if (frameId !== 0 || !url.startsWith("http")) return;
  if (["localhost", "127.0.0.1"].includes(new URL(url).hostname)) return;

  const { allowed = [] } = await chrome.storage.session.get("allowed");
  if (allowed.includes(url)) return;

  const response = await fetch("http://127.0.0.1:8001/scan", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ url }),
  });
  const result = await response.json();
  if (result.verdict === "Safe") return;

  const query = new URLSearchParams({ url, verdict: result.verdict });
  chrome.tabs.update(tabId, { url: chrome.runtime.getURL("warn.html") + "?" + query });
});