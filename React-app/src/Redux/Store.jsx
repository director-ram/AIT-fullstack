import { configureStore } from "@reduxjs/toolkit";
import cartOper from "./CartSlice"
export const store = configureStore({ reducer: { cart: cartOper } })