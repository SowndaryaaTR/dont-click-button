import { useState } from "react";

function App() {
  const [clicks, setClicks] = useState(0);

  const handleClick = async () => {
    const res = await fetch("https://dont-click-button.onrender.com/click", {
      method: "POST",
    });

    const data = await res.json();
    setClicks(data.clicks);
  };

  return (
    <div style={{ padding: 40 }}>
      <button onClick={handleClick}>
        Don't click the button
      </button>

      <p>Clicks: {clicks}</p>
    </div>
  );
}

export default App;
