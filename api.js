import axios from "axios";

export async function scanUrl(url) {
  const { data } = await axios.post("/scan", { url }, { timeout: 90000 });
  return data;
}