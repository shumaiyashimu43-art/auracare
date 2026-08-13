// sw.js - ব্যাকগ্রাউন্ড সার্ভিস ওয়ার্কার অ্যালার্ম ও নোটিফিকেশনের জন্য
self.addEventListener('install', (event) => {
    self.skipWaiting();
});

self.addEventListener('activate', (event) => {
    event.waitUntil(self.clients.claim());
});

// মেইন ফাইল থেকে মেসেজ রিসিভ করে নোটিফিকেশন অ্যালার্ম দেখানো
self.addEventListener('message', (event) => {
    if (event.data && event.data.type === 'MEDICINE_REMINDER') {
        const options = {
            body: event.data.body,
            icon: 'https://cdn-icons-png.flaticon.com/512/822/822143.png', 
            vibrate: [300, 150, 300, 150, 300], 
            tag: 'medicine-alarm',
            renotify: true,
            requireInteraction: true
        };
        event.waitUntil(
            self.registration.showNotification(event.data.title, options)
        );
    }
});

// নোটিফিকেশনে ক্লিক করলে অ্যাপ উইন্ডো সামনে আসবে
self.addEventListener('notificationclick', (event) => {
    event.notification.close();
    event.waitUntil(
        clients.matchAll({ type: 'window', includeUncontrolled: true }).then((clientList) => {
            if (clientList.length > 0) return clientList[0].focus();
            return clients.openWindow('/');
        })
    );
});