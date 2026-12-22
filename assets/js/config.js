/* Edit these values — used across every page */
window.RG={
  whatsapp:"919999999999",            // country code + number, digits only (placeholder)
  rates:{gold:null,silver:null},      // ₹ per gram, filled from the feed
  feed:{
    url:"https://api.oropocket.com/public/prices",  // no key; limit 10 requests/min per IP
    every:60000                       // refresh interval, ms
  }
};
