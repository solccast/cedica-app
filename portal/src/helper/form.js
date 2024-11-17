import axios from 'axios';

const addDataMessage = (data) => {
    return {
        ...data,
        status: "create",
        created_at: new Date().toISOString(), //Consultar
        closed_at: new Date().toISOString() //Consultar
    }    
}


const sendMessage = async (data) => {

    const dataToSend = addDataMessage(data);
    
    try {
        const response = await axios.post(`${import.meta.env.VITE_BASE_URL}/api/messages/`, dataToSend);
        return response.data;
    } catch (error) {
        console.error(error);
        throw error;
    }
}

export {
    sendMessage
}