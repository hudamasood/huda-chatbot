import React from 'react';

function ChatMessage({ message, isBot, relevant }) {
  return (
    <div className={`message ${isBot ? 'bot-message' : 'user-message'}`}>
      <div className="message-content">
        {message}
      </div>
    </div>
  );
}

export default ChatMessage;
