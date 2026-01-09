import React, { useState, useEffect, useRef } from 'react';
import axios from 'axios';

function App() {
  const [query, setQuery] = useState('');
  const [chatHistory, setChatHistory] = useState([
    { sender: 'ai', text: "Welcome! I'm your video assistant. How can I help you today?" }
  ]);
  const [loading, setLoading] = useState(false);
  const scrollRef = useRef(null);

  // Auto-scroll to bottom whenever history changes
  useEffect(() => {
    if (scrollRef.current) {
      scrollRef.current.scrollTop = scrollRef.current.scrollHeight;
    }
  }, [chatHistory, loading]);

  const sendMessage = async () => {
    if (!query.trim()) return;

    const userMsg = { sender: 'user', text: query };
    setChatHistory(prev => [...prev, userMsg]);
    setQuery('');
    setLoading(true); // Show a "thinking" state
    
    try {
      const response = await axios.post('http://localhost:8000/get-message', {
        user_query: query
      });

      setChatHistory(prev => [...prev, { sender: 'ai', text: response.data.data }]);
    } catch (error) {
      console.error("Error:", error);
      setChatHistory(prev => [...prev, { sender: 'ai', text: "Error: Could not reach the server." }]);
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="flex flex-col h-screen bg-[#f0f2f5] font-sans">
      {/* Header - Traditional Chat Look */}
      <div className="bg-blue-700 text-white p-4 shadow-md flex items-center justify-between">
        <h1 className="text-xl font-semibold">Video AI Assistant</h1>
        <div className="text-xs bg-blue-500 px-2 py-1 rounded">Online</div>
      </div>

      {/* Chat Area */}
      <div 
        ref={scrollRef}
        className="flex-1 overflow-y-auto p-4 md:px-20 lg:px-64 space-y-4 scroll-smooth"
      >
        {chatHistory.map((msg, index) => (
          <div 
            key={index} 
            className={`flex ${msg.sender === 'user' ? 'justify-end' : 'justify-start'}`}
          >
            <div className={`p-4 rounded-2xl shadow-sm max-w-[85%] ${
              msg.sender === 'user' 
                ? 'bg-blue-600 text-white rounded-tr-none' 
                : 'bg-white text-gray-800 border border-gray-200 rounded-tl-none'
            }`}>
              <p className="whitespace-pre-wrap leading-relaxed">{msg.text}</p>
              <span className="text-[10px] opacity-50 mt-2 block text-right">
                {msg.sender === 'user' ? 'You' : 'AI'}
              </span>
            </div>
          </div>
        ))}

        {loading && (
          <div className="flex justify-start">
            <div className="bg-white p-4 rounded-2xl border border-gray-200 animate-pulse text-gray-400">
              AI is thinking...
            </div>
          </div>
        )}
      </div>

      {/* Input Area */}
      <div className="bg-white p-4 border-t border-gray-300 md:px-20 lg:px-64">
        <div className="flex items-center gap-3 bg-gray-100 p-2 rounded-full px-4 shadow-inner">
          <input 
            className="flex-1 bg-transparent focus:outline-none text-gray-700 py-1"
            value={query}
            onChange={(e) => setQuery(e.target.value)}
            onKeyDown={(e) => e.key === 'Enter' && sendMessage()}
            placeholder="Type your message..."
          />
          <button 
            onClick={sendMessage}
            disabled={loading}
            className={`p-2 rounded-full transition-all ${
              loading ? 'bg-gray-400' : 'bg-blue-600 hover:bg-blue-700'
            } text-white`}
          >
            <svg xmlns="http://www.w3.org/2000/svg" fill="none" viewBox="0 0 24 24" strokeWidth={2} stroke="currentColor" className="w-5 h-5">
              <path strokeLinecap="round" strokeLinejoin="round" d="M6 12L3.269 3.126A59.768 59.768 0 0121.485 12 59.77 59.77 0 013.27 20.876L5.999 12zm0 0h7.5" />
            </svg>
          </button>
        </div>
      </div>
    </div>
  );
}

export default App;