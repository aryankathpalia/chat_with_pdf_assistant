css = '''
<style>
/* chat container */
.chat-message {
    background-color: #ffffff;
    border-radius: 14px;
    padding: 1rem 1.5rem;
    display: flex;
    align-items: flex-start;
    margin: 1.2rem 0;
    box-shadow: 0 2px 6px rgba(0,0,0,0.08);
    transition: background 0.2s ease-in-out;
}

/* user message */
.chat-message.user {
    background-color: #E0F2FF;
    border-left: 4px solid #00bfa6;
}

/* bot message */
.chat-message.bot {
    background-color: #F8F9FA;
    border-left: 4px solid #00bfa6;
}

/* avatar */
.chat-message .avatar {
    flex-shrink: 0;
    margin-right: 1.2rem;
}

.chat-message .avatar img {
    width: 56px;
    height: 56px;
    border-radius: 50%;
    object-fit: cover;
    box-shadow: 0 2px 4px rgba(0,0,0,0.15);
    border: 2px solid #fff;
}

/* text */
.chat-message .message {
    color: #111;
    font-size: 1.05rem;
    line-height: 1.6;
    word-wrap: break-word;
    flex-grow: 1;
}
</style>
'''

bot_template = '''
<div class="chat-message bot">
    <div class="avatar">
        <img src="https://i.ibb.co/qYL6B3fF/bot-avatar.png" alt="Bot Avatar">
    </div>
    <div class="message">{{MSG}}</div>
</div>
'''

user_template = '''
<div class="chat-message user">
    <div class="avatar">
        <img src="https://i.ibb.co/JRbK0NDP/user-avatar.png" alt="User Avatar">
    </div>
    <div class="message">{{MSG}}</div>
</div>
'''
