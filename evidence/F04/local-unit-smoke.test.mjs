import {test} from 'node:test';
import assert from 'node:assert/strict';
import { ShoppingCart } from './shopping-cart.mjs';
const map=new Map();
global.window={localStorage:{getItem:k=>map.get(k)??null,setItem:(k,v)=>map.set(k,String(v)),removeItem:k=>map.delete(k)}};
function reset(){map.clear();ShoppingCart.LISTENERS=[];}
test('UT-F04-001 empty',()=>{reset();assert.deepEqual(ShoppingCart.getCartContents(),[]);assert.equal(ShoppingCart.isItemInCart(4),false)});
test('UT-F04-002 add, persist and notify',()=>{reset();let n=0;ShoppingCart.registerCartListener({forceUpdate:()=>n++});ShoppingCart.addItem(4);assert.deepEqual(ShoppingCart.getCartContents(),[4]);assert.equal(ShoppingCart.isItemInCart(4),true);assert.deepEqual(JSON.parse(window.localStorage.getItem('cart-contents')),[4]);assert.equal(n,1)});
test('UT-F04-003 duplicate',()=>{reset();ShoppingCart.addItem(4);ShoppingCart.addItem(4);assert.deepEqual(ShoppingCart.getCartContents(),[4])});
test('UT-F04-004 remove and absent remove',()=>{reset();ShoppingCart.addItem(4);ShoppingCart.addItem(0);ShoppingCart.removeItem(4);assert.deepEqual(ShoppingCart.getCartContents(),[0]);ShoppingCart.removeItem(4);assert.deepEqual(ShoppingCart.getCartContents(),[0]);assert.equal(ShoppingCart.isItemInCart(4),false)});
test('UT-F04-005 reset',()=>{reset();ShoppingCart.setCartContents([4,0]);let n=0;ShoppingCart.registerCartListener({forceUpdate:()=>n++});ShoppingCart.resetCart();assert.equal(window.localStorage.getItem('cart-contents'),null);assert.deepEqual(ShoppingCart.getCartContents(),[]);assert.equal(n,1)});
