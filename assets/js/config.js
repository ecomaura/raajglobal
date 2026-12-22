/* Edit these values — used across every page */
window.RG={
  whatsapp:"919999999999",            // country code + number, digits only (placeholder)
  rates:{gold:null,silver:78.5},      // ₹ per gram. gold comes from the live feed; silver is manual
  feed:{
    url:"https://bcast.kakagold.xyz/VOTSBroadcastStreaming/Services/xml/GetLiveRateByTemplateID/kaka",
    goldId:"4433",                    // GOLD 999 IMP (incl. GST), quoted per 10 g
    every:5000                        // refresh interval, ms
  },
  updated:"18 Dec, 10:30 AM"            // for the manual silver rate
};
