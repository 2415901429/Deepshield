import { useEffect, useState } from "react";
import { HashRouter, Routes, Route, Link } from "react-router-dom";
import { Shield } from "lucide-react";
import Home from "./pages/Home.jsx";
import Result from "./pages/Result.jsx";
import History from "./pages/History.jsx";

export default function App() {
  const [scans, setScans] = useState(
    () => JSON.parse(localStorage.getItem("my-scans") || "[]")
  );

  useEffect(() => {
    localStorage.setItem("my-scans", JSON.stringify(scans));
  }, [scans]);

  const addScan = (scan) => setScans((old) => [scan, ...old]);

  return (
    <HashRouter>
      <div className="mx-auto max-w-4xl px-5">
        <nav className="mb-10 flex justify-between border-b border-neutral-800 py-5">
          <Link to="/" className="flex items-center gap-2"><Shield size={20} /> DeepShield</Link>
          <Link to="/history">History</Link>
        </nav>
        <Routes>
          <Route path="/" element={<Home addScan={addScan} scans={scans} />} />
          <Route path="/result" element={<Result scan={scans[0]} />} />
          <Route path="/history" element={<History scans={scans} />} />
        </Routes>
      </div>
    </HashRouter>
  );
}