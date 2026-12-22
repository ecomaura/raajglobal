/* Edit these values — used across every page */
window.RG={
  whatsapp:"919999999999",            // country code + number, digits only (placeholder)
  rates:{gold:null,gold995:null,silver:null},  // ₹ per gram incl. GST, calculated from the feed
  // premium over converted spot, before GST. Recheck against your supplier often.
  // premium = supplier rate / (spot INR per ounce / 31.1035 * 0.999) - 1
  premium:{gold:0.191,silver:null},   // silver null = "Price on request"
  gst:0.03,
  feed:{
    url:"https://api.gold-api.com/price/",  // free, no key
    every:30000                       // the source updates every 30 s
  }
};
